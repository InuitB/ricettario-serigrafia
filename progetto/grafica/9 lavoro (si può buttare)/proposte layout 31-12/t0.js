window.F=[...document.querySelectorAll('iframe')];window.err=[];window.q=(f,x)=>f.contentDocument.querySelector('[data-x='+x+']');window.st=f=>f.contentDocument.querySelector('[ref]')._prova.stato();window.A=ms=>new Promise(r=>setTimeout(r,ms));
F.forEach((f,i)=>f.contentWindow.addEventListener('error',e=>err.push([i+1,e.message])));
