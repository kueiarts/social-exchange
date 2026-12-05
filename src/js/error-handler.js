
window.addEventListener("error",function(e){if(e.target&&e.target.tagName&&e.target.tagName!=="SCRIPT")return;var el=document.getElementById("results");if(el){el.textContent="Interface error. Reload the local page; if it persists, report this message: "+(e.message||"script failed");el.dataset.state="error";}});
