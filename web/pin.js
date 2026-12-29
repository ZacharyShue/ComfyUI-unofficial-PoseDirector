function pdEnglish(){
 const requested=new URLSearchParams(location.search).get('lang')
 if(requested==='zh'||requested==='en')return requested==='en'
 try{return localStorage.getItem('posedirector.language')!=='zh'}catch{return true}
}
import { app } from "../../scripts/app.js";
import { api } from "../../scripts/api.js";

const editorUrl = new URL("./editor.html", import.meta.url).href;
function edit(node, widget, source, button) {
    if (!source) return alert((pdEnglish()?"Connect one image and run once.":"请先连接一张图片并运行一次工作流，以获取底图。"));
    let previous;
    try {
        previous = widget.value ? JSON.parse(widget.value) : null;
        if (widget.value && (previous?.version !== 1 || !previous.data)) throw Error();
    } catch {
        return alert((pdEnglish()?"Invalid annotation data. Back up the workflow, add a new Prompt Pin and import the .pd.json file.":"标注数据损坏或版本不支持。请先备份工作流，再添加新的 Prompt Pin 节点并导入 .pd.json。"));
    }
    const initial = widget.value;
    if (previous && previous.digest !== source.digest) {
        if (!confirm((pdEnglish()?"Image changed. Reuse annotations? Cancel to start over.":"底图已变更。是否在新图上沿用旧标注？选择取消后可改为空白。"))) {
            if (!confirm((pdEnglish()?"Start blank? Original data stays until Apply.":"以空白标注开始？应用前保留原数据。"))) return;
            previous = null;
        }
    }
    const modal = document.createElement("dialog");
    modal.style.cssText = "width:97vw;height:95vh;max-width:none;max-height:none;padding:0;border:1px solid #555;background:#18191e;color:white;border-radius:12px;";
    const frame = document.createElement("iframe");
    frame.title = "PoseDirector Prompt Pin";
    frame.style.cssText = "width:100%;height:100%;border:none;display:block";
    const controller = new AbortController();
    const loading = document.createElement("button");
    loading.textContent = (pdEnglish()?"Loading image · Cancel":"正在读取底图 · 取消");
    modal.append(loading);
    function close() { controller.abort(); modal.close(); modal.remove(); }
    loading.onclick = close;
    modal.addEventListener("cancel", e => {
        e.preventDefault();
        if (!frame.contentWindow.pdCanClose || frame.contentWindow.pdCanClose()) close();
    });
    const url = "/view?" + new URLSearchParams({filename:source.filename, type:"temp", subfolder:""});
    frame.onload = async () => {
        try {
            const resp = await api.fetchApi(url, {signal: controller.signal});
            if (!resp.ok) throw Error((pdEnglish()?"Temporary image expired. Run again.":"临时底图失效，请重新运行节点"));
            const blob = await resp.blob();
            const reader = new FileReader();
            const src = await new Promise((resolve,reject)=>{
                reader.onload=()=>resolve(reader.result); reader.onerror=reject; reader.readAsDataURL(blob);
            });
            if (controller.signal.aborted) return;
            loading.remove();
            frame.contentWindow.pdInit(src, previous, state => {
                if (widget.value !== initial || !node.graph || node.__pdSource?.digest !== source.digest) throw Error((pdEnglish()?"Input changed or node removed. Reopen editor.":"节点已删除或输入已变更，请重开编辑器"));
                const str = JSON.stringify({...state, digest:source.digest});
                node.graph.beforeChange?.();
                widget.value = str;
                widget.callback?.(str);
                button.name = (pdEnglish()?"Edit · ":"编辑标注 · ")+state.regions.regions.length+(pdEnglish()?" regions · Run again":" 区 · 请运行");
                node.graph.afterChange?.();
                node.setDirtyCanvas(true,true);
            }, close, [node.graph?.id ?? "graph", node.id, source.digest].join("/"));
            frame.focus();
        } catch(err) {if (controller.signal.aborted) return; close(); alert((pdEnglish()?"Cannot open Prompt Pin. ":"Prompt Pin 无法打开编辑器。")+err.message);}
    };
    document.body.append(modal);
    modal.showModal();
    frame.src = editorUrl;
    modal.append(frame);
}

const installed = new WeakSet();
function attach(node) {
    if ((node.constructor?.comfyClass ?? node.comfyClass ?? node.type) !== "PDPromptPin" || installed.has(node)) return;
    const w = node.widgets?.find(x => x.name === "pd_state");
    if (!w || typeof node.addWidget !== "function") {
        console.warn("PoseDirector: pd_state or addWidget unavailable. Check frontend compatibility.");
        return;
    }
    // Keep the serialized STRING type and original port order.
    w.hidden = true;
    w.computeSize = () => [0, -4];
    w.draw = () => {};
    w.serializeValue = () => w.value || "";
    const b = node.addWidget("button", (pdEnglish()?"Connect image and run once":"连接图片并运行一次"), null,
        () => edit(node, w, node.__pdSource, b), {serialize:false});
    installed.add(node);
    const previous = node.onExecuted;
    node.onExecuted = function(message, ...args) {
        previous?.call(this, message, ...args);
        const src = message?.pd_source?.[0];
        if (!src) return;
        node.__pdSource = src;
        const label = {changed:(pdEnglish()?"Image changed · Review":"底图已变更 · 重新标注"), ready:(pdEnglish()?"Edit regions · Applied":"编辑标注 · 已应用"),
            invalid:(pdEnglish()?"Check annotation version":"标注版本异常 · 查看说明"), new:(pdEnglish()?"Open region editor":"打开标注编辑器")};
        b.name = (label[src.status] || (pdEnglish()?"Open region editor":"打开标注编辑器"))+"  "+src.width+"×"+src.height;
        node.setDirtyCanvas?.(true,true);
    };
    if (node.size) node.setSize?.([Math.max(320,node.size[0]), Math.max(165,node.size[1])]);
}

app.registerExtension({
    name: "PoseDirector.PromptPin",
    nodeCreated(node) {
        try { attach(node); }
        catch (error) { console.error("PoseDirector: editor initialization failed", error); }
    }
});
