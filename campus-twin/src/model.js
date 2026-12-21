// Each part holds three int32 delta streams (mm), three RGB byte streams,
// then an int32 delta stream for triangle indices. See tools/export.py.
import * as T from 'three'

export const asset = name => window.BUNDLED?.[name] || './' + name
export const outline = [[-588,-264],[-582,382],[-570,406],[-536,422],[-276,464],[-197,472],[-114,468],[358,393],[404,378],[443,354],[472,314],[488,271],[490,226],[439,-286],[431,-301],[-559,-302],[-578,-290]]

async function readMeshes(scene,material) {
  const res=await fetch(asset('campus.bin.gz'))
  if(!res.ok) throw Error('模型读取失败')
  const buffer=await new Response(res.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
  const bytes=new DataView(buffer), n=bytes.getUint32(0,true)
  const parts=JSON.parse(new TextDecoder().decode(new Uint8Array(buffer,4,n)))
  let offset=4+n
  for(const [count,len,group,name] of parts){
    const pos=new Float32Array(count*3)
    const color=new Uint8Array(count*3)
    const index=new Uint32Array(len)
    for(let axis=0;axis<3;axis++){
      let v=0
      for(let i=axis;i<pos.length;i+=3,offset+=4){
        v+=bytes.getInt32(offset,true)
        pos[i]=v*.001
      }
    }
    for(let c=0;c<3;c++){
      for(let j=c;j<color.length;j+=3)color[j]=bytes.getUint8(offset++)
    }
    let v=0
    for(let i=0;i<len;i++,offset+=4)index[i]=(v+=bytes.getInt32(offset,true))
    const geo = new T.BufferGeometry()
    geo.setAttribute('position',new T.BufferAttribute(pos,3))
    geo.setAttribute('pigment',new T.BufferAttribute(color,3,true))
    geo.setIndex(new T.BufferAttribute(index,1))
    geo.computeBoundingSphere()
    const mesh = new T.Mesh(geo,material)
    mesh.userData.group=group
    mesh.name=name
    scene.add(mesh)
  }
}

// The light and the campus are static. Render the sun's depth map only when
// a geometry layer changes, and reuse it for all subsequent camera views.
const vs = `
  attribute vec3 pigment;
  uniform mat4 lightMatrix;
  varying vec3 surface;
  varying vec3 base;
  varying vec3 lightPoint;
  void main() {
    surface=position;
    base=pigment;
    lightPoint=(lightMatrix*vec4(position,1.)).xyz*.5+.5;
    gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
  }
`
const fs = `
  varying vec3 surface;
  varying vec3 base;
  varying vec3 lightPoint;
  uniform sampler2D shadowDepth;
  uniform sampler2D overhead;
  uniform sampler2D metrics;
  uniform float themed;
  uniform vec3 toSun;
  uniform float texel;
  uniform float dusk;
  float horizon(vec2 uv,vec2 offset){
    float h=100.-160.*texture2D(overhead,uv+offset/vec2(1120.,820.)).r;
    return smoothstep(.5,4.,h-surface.z);
  }
  // Approximate contact shadows from the static overhead height field.
  float occlusion(){
    vec2 uv=(surface.xy+vec2(610.,330.))/vec2(1120.,820.);
    float cover=0.;
    vec2 p=vec2(1.0,0.0);
    for(int i=0;i<8;i++){
      cover+=horizon(uv,p*2.)*.58+horizon(uv,p*6.)*.30+horizon(uv,p*13.)*.12;
      p=mat2(.7071,.7071,-.7071,.7071)*p;
    }
    return cover*.125;
  }
  float hash(vec2 p){
    vec3 h=fract(p.xyx*vec3(.1031,.1030,.0973));
    h+=dot(h,h.yxz+33.33);
    return fract((h.x+h.y)*h.z);
  }
  float noise(vec2 p){
    vec2 q=floor(p),f=fract(p);
    f=f*f*(3.-2.*f);
    return mix(mix(hash(q),hash(q+vec2(1.,0.)),f.x),mix(hash(q+vec2(0.,1.)),hash(q+1.),f.x),f.y)-.5;
  }
  float visibility(float slope){
    float lit=0.;
    float target=lightPoint.z - (0.00013 + 0.00024 * (1.-slope));
    for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){
      float z=texture2D(shadowDepth,lightPoint.xy + vec2(float(x),float(y))*texel).x;
      lit+=step(target,z);
    }
    return lit/9.;
  }
  void main(){
    vec3 normal=normalize(cross(dFdx(surface),dFdy(surface)));
    float sun=max(dot(normal,toSun),0.);
    float vis=visibility(sun);
    vec3 col=base;
    float grass=step(col.r*1.08,col.g)*step(col.b*1.06,col.g);
    float water=step(col.r*1.48,col.b)*step(col.r*1.5,col.g)*step(surface.z,.05);
    col=mix(col,col*vec3(.91,.995,1.085),grass);
    col=mix(col,vec3(.24,.68,.73),water*.83);
    if(surface.z<.25){
      float grain=noise(surface.xy*.07)*.09+noise(surface.xy*.32)*.05+noise(surface.xy*.68)*.045;
      col*=1.+grain*(.32+grass+water);
    }
    vec3 ambient=vec3(.635,.705,.80)+vec3(.045)*max(normal.z,0.);
    vec3 direct=vec3(.475,.414,.335)*sun*vis;
    col*=ambient+direct;
    col*=1.-occlusion()*.245;
    col=mix(vec3(dot(col,vec3(.21,.72,.07))),col, .94);
    col=(col-.46)*1.055+.463;
    vec3 night=col*vec3(.31,.46,.63)+vec3(.011,.031,.061);
    if(surface.z>1.6 && base.b>base.r*1.23 && base.b>base.g && abs(normal.z)<.4) {
      float lit=step(.38,fract(sin(dot(floor(surface/vec3(6.,6.,4.)),vec3(3.,7.,11.)))*56.29));
      night=mix(night,vec3(1.,.825,.52),lit*.91);
    }
    col=mix(col,night,dusk);
    if(themed>.5 && surface.z>=0.){
      vec4 data=texture2D(metrics,(surface.xy+vec2(610.,330.))/vec2(1120.,820.));
      float weight=data.a*mix(.29,.83,smoothstep(.22,1.5,surface.z));
      float value=dot(col,vec3(.28,.61,.11));
      col=mix(col,data.rgb*(.50+value*.68),weight);
    }
    gl_FragColor=vec4(col,1.);
  }
`

export async function createModel(canvas) {
  const context=canvas.getContext('webgl2',{antialias:true,alpha:true,preserveDrawingBuffer:false})
  if(!context) throw Error('此浏览器不支持 WebGL 2')
  const renderer=new T.WebGLRenderer({canvas,context,antialias:true,alpha:true})
  renderer.setClearColor(0,0)
  const scene=new T.Scene(), camera=new T.OrthographicCamera(-1,1,1,-1,50,3500)
  const sun=new T.OrthographicCamera(-745,745,680,-680,50,2350)
  sun.up.set(0,0,1)
  const center=new T.Vector3(-48,68,0)
  const light=new T.Vector3(-.94,.21,1.31).normalize()
  sun.position.copy(center).addScaledVector(light,1200)
  sun.lookAt(center)
  sun.updateMatrixWorld()
  const size=Math.min(4096,renderer.capabilities.maxTextureSize)
  const above=new T.OrthographicCamera(-610,510,490,-330,0,160)
  above.position.z=100
  const heightField=new T.WebGLRenderTarget(2048,1536,{
    depthTexture:new T.DepthTexture(2048,1536,T.UnsignedIntType),
    minFilter:T.NearestFilter,magFilter:T.NearestFilter,format:T.RedFormat
  })
  const field=document.createElement('canvas')
  field.width=1120
  field.height=820
  const ctx=field.getContext('2d')
  const metrics=new T.CanvasTexture(field)
  metrics.generateMipmaps=false
  metrics.minFilter=T.LinearFilter
  function setMetrics(regions){
    material.uniforms.themed.value=regions?1:0
    if(!regions)return
    ctx.clearRect(0,0,field.width,field.height)
    for(const {bounds:[x,y,u,v],color} of regions){
      ctx.fillStyle=color
      ctx.fillRect(x+610,490-v,u-x,v-y)
    }
    metrics.needsUpdate=true
  }
  const shadow=new T.WebGLRenderTarget(size,size,{
    depthTexture:new T.DepthTexture(size,size,T.UnsignedIntType),
    minFilter:T.NearestFilter,magFilter:T.NearestFilter,format:T.RedFormat
  })
  const material=new T.ShaderMaterial({
    uniforms:{
      lightMatrix:{value:new T.Matrix4().multiplyMatrices(sun.projectionMatrix,sun.matrixWorldInverse)},
      toSun:{value:light},shadowDepth:{value:shadow.depthTexture},overhead:{value:heightField.depthTexture},
      metrics:{value:metrics},themed:{value:0},
      texel:{value:1/size},dusk:{value:0}
    },
    vertexShader:vs,fragmentShader:fs,side:T.DoubleSide
  })
  await readMeshes(scene,material)
  const depthOnly=new T.MeshBasicMaterial({side:T.DoubleSide,colorWrite:false})
  let lastTrees, oldW=0,oldH=0
  function render(view) {
    const {w,h,cx,cy,scale,x,y,z,a,e,trees,night}=view
    if(lastTrees!==trees){
      lastTrees=trees
      for(const mesh of scene.children) mesh.visible=trees||mesh.userData.group!=='trees'
      renderer.setRenderTarget(shadow)
      scene.overrideMaterial=depthOnly
      renderer.render(scene,sun)
      renderer.setRenderTarget(heightField)
      renderer.render(scene,above)
      scene.overrideMaterial=null
      renderer.setRenderTarget(null)
    }
    if(w!==oldW || h!==oldH) {
      oldW=w
      oldH=h
      renderer.setPixelRatio(Math.min(2, Math.max(1.15,devicePixelRatio),Math.sqrt(4600000/(w*h))))
      renderer.setSize(w,h,false)
    }
    material.uniforms.dusk.value=night?1:0
    camera.left=-cx/scale
    camera.right=(w-cx)/scale
    camera.top=cy/scale
    camera.bottom=(cy-h)/scale
    const se=Math.sin(e),ce=Math.cos(e),sa=Math.sin(a),ca=Math.cos(a)
    camera.position.set(x+sa*ce*1700,y-ca*ce*1700,z+se*1700)
    camera.up.set(-sa*se,ca*se,ce)
    camera.lookAt(x,y,z)
    camera.updateProjectionMatrix()
    renderer.render(scene,camera)
  }
  return {render,setMetrics}
}
