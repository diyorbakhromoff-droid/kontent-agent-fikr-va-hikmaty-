// app theme: slow drifting dot pattern + soft blobs (deterministic in t)
(function(){
  const R=window.render;
  window.render=function(t){
    const p=document.getElementById('pat'); if(p) p.style.transform=`translate(${(t*9)%54}px,${(t*-14)%54}px)`;
    document.querySelectorAll('.blob').forEach((b,i)=>{b.style.transform=`translate(${Math.sin(t*.25+i*2)*60}px,${Math.cos(t*.2+i)*80}px)`});
    R(t);
  };
})();
