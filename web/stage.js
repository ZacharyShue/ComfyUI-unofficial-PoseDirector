function pdEnglish(){
 const requested=new URLSearchParams(location.search).get('lang')
 if(requested==='zh'||requested==='en')return requested==='en'
 try{return localStorage.getItem('posedirector.language')!=='zh'}catch{return true}
}
import { app } from "../../scripts/app.js";
import { api } from "../../scripts/api.js";

async function getPlate(filename) {
    const query = new URLSearchParams({ filename, type: "temp", subfolder: "" });
    const response = await api.fetchApi("/view?" + query);
    if (!response.ok) throw Error((pdEnglish()?"Cannot fetch background. Run again.":"无法获取背景图片，请重新运行工作流。"));
    const blob = await response.blob();
    return new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(reader.result);
        reader.onerror = () => reject(Error((pdEnglish()?"Cannot read node background.":"无法读取节点背景。")));
        reader.readAsDataURL(blob);
    });
}

const bound = new WeakSet();
function show(node, state, button) {
    const size = node.__pdStage;
    if (!size) return alert((pdEnglish()?"Run once to get input dimensions.":"请先运行一次工作流，获取输入的宽高。"));
    const initial = state.value;
    const dialog = document.createElement("dialog");
    dialog.style.cssText = "width:97vw;height:95vh;max-width:none;max-height:none;background:#18191e;padding:0;border:1px solid #555;border-radius:12px";
    const frame = document.createElement("iframe");
    frame.title = "PoseDirector Stage";
    frame.style.cssText = "width:100%;height:100%;border:none;display:block";
    const close = () => { dialog.close(); dialog.remove(); };
    dialog.oncancel = e => { e.preventDefault(); close(); };
    frame.onload = async () => {
        try {
            const init = frame.contentWindow.pdStageInit;
            if (!init) throw Error((pdEnglish()?"Check WebGL 2 acceleration or refresh.":"请检查浏览器 WebGL 2 加速或刷新页面。"));
            const saved = initial ? JSON.parse(initial) : null;
            const plateURL = size.filename ? await getPlate(size.filename) : null;
            if (!dialog.open) return;
            await init({...size, plateURL, hadPlate: !!saved?.backgroundDigest}, saved?.scene, snapshot => {
                if (!node.graph || node.__pdStage !== size || state.value !== initial)
                    throw Error((pdEnglish()?"Input changed. Reopen Stage.":"输入已更新，请重新打开视窗。"));
                const encoded = JSON.stringify(snapshot);
                node.graph.beforeChange?.();
                state.value = encoded;
                state.callback?.(encoded);
                node.graph.afterChange?.();
                button.name = (pdEnglish()?"Applied ":"已应用 ")+size.width+" × "+size.height+(pdEnglish()?" · Run again":" · 请运行");
                node.setDirtyCanvas?.(true,true);
            },close);
            frame.focus();
        } catch (e) { close(); alert((pdEnglish()?"Cannot open Stage. ":"Stage 无法打开。")+e.message); }
    };
    document.body.append(dialog);
    dialog.showModal();
    frame.src = new URL("./stage.html",import.meta.url).href;
    dialog.append(frame);
}

app.registerExtension({
    name:"PoseDirector.Stage",
    nodeCreated(node) {
        if ((node.constructor?.comfyClass ?? node.comfyClass ?? node.type) !== "PDStage" || bound.has(node)) return;
        const state = node.widgets?.find(w=>w.name==="stage_state");
        if (!state || !node.addWidget) return;
        state.hidden=true;
        state.computeSize=()=>[0,-4];
        state.draw=()=>{};
        state.serializeValue=()=>state.value||"";
        const button = node.addWidget("button",(pdEnglish()?"Run once to get size":"先运行获取画幅"),null,()=>show(node,state,button),{serialize:false});
        bound.add(node);
        const previous=node.onExecuted;
        node.onExecuted=function(message,...args) {
            previous?.call(this,message,...args);
            const src=message?.pd_stage?.[0];
            if(!src) return;
            node.__pdStage=src;
            button.name=(src.ready?(pdEnglish()?"Edit scene · ":"编辑场景 · "):(pdEnglish()?"Open and apply · ":"打开视窗并应用 · "))+src.width+" × "+src.height;
            node.setDirtyCanvas?.(true,true);
        };
        if(node.size)node.setSize?.([Math.max(315,node.size[0]),Math.max(195,node.size[1])]);
    }
});
