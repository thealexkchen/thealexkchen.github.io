/* Strict TIFF subset: author-deposited 20ExM uint8 lossless single-channel images, odd/even pages paired as RIM1/2 and PSD95. */
function decodeTiff(buffer) {
 const d=new DataView(buffer);
 const le=d.getUint8(0)===73&&d.getUint8(1)===73;
 if(!le||d.getUint16(2,true)!==42)throw Error('Unsupported TIFF header');
 const bytes=new Uint8Array(buffer), u16=o=>d.getUint16(o,true), u32=o=>d.getUint32(o,true);
 let off=u32(4),frames=[],width=0,height=0,seen=new Set();
 while(off){
   if(seen.has(off)||off+2>buffer.byteLength)throw Error('Invalid IFD chain');seen.add(off);
   const count=u16(off),tags={};
   if(off+2+12*count+4>buffer.byteLength)throw Error('Truncated IFD');
   for(let i=0;i<count;i++){
     const q=off+2+i*12, tag=u16(q),type=u16(q+2),n=u32(q+4);
     const sz=type===3?2:type===4?4:type===1?1:0;
     if(!sz)continue; let at=n*sz<=4?q+8:u32(q+8);
     if(at+n*sz>buffer.byteLength)throw Error('Bad TIFF tag pointer');
     tags[tag]=Array.from({length:n},(_,j)=>sz===1?d.getUint8(at+j):sz===2?u16(at+j*2):u32(at+j*4));
   }
   const w=tags[256]?.[0],h=tags[257]?.[0],bits=tags[258]?.[0],compression=tags[259]?.[0],samples=tags[277]?.[0]||1;
   if(!w||!h||bits!==8||compression!==1||samples!==1||tags[262]?.[0]!==1||tags[274]?.[0]!==1)throw Error('Unsupported cropped TIFF format');
   if(frames.length&&(w!==width||h!==height))throw Error('Inconsistent page dimensions');width=w;height=h;
   const offsets=tags[273]||[],lengths=tags[279]||[];if(offsets.length!==lengths.length)throw Error('Bad strip list');
   const frame=new Uint8Array(w*h);let p=0;
   for(let j=0;j<offsets.length;j++){if(offsets[j]+lengths[j]>bytes.length||p+lengths[j]>frame.length)throw Error('Invalid TIFF strip');frame.set(bytes.subarray(offsets[j],offsets[j]+lengths[j]),p);p+=lengths[j]}
   if(p!==frame.length)throw Error('Truncated image plane');
   frames.push(frame);off=u32(off+2+12*count);
 }
 if(!frames.length||frames.length%2)throw Error('Expected two interleaved channels and even page count');
 const nz=frames.length/2, volume=[new Uint8Array(nz*width*height),new Uint8Array(nz*width*height)];
 frames.forEach((a,i)=>volume[i%2].set(a,Math.floor(i/2)*width*height));return {nx:width,ny:height,nz,volume};
}
if(typeof module!=='undefined')module.exports={decodeTiff};
