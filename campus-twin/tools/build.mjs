import {build} from 'esbuild'
import {mkdir, cp, readFile, writeFile} from 'node:fs/promises'
import {fileURLToPath} from 'node:url'

process.chdir(fileURLToPath(new URL('..', import.meta.url)))
await mkdir('dist', {recursive:true})
await cp('public','dist',{recursive:true})
const { outputFiles:[script] } = await build({
  entryPoints:['src/app.js'], bundle:true, minify:true, format:'iife',
  target:['es2022'], legalComments:'inline', write:false
})
const html = await readFile('src/index.html','utf8')
const styles = await readFile('src/styles.css','utf8')
const notices = await readFile('THIRD_PARTY_NOTICES.txt','utf8')
await writeFile('dist/THIRD_PARTY_NOTICES.txt',notices)
await writeFile('dist/app.js', script.contents)
await writeFile('dist/styles.css',styles)
await writeFile('dist/index.html',html)
const media = {}
for (const file of ['campus.bin.gz','view1.webp','view7.webp']) {
  media[file] = 'data:' + (file.endsWith('webp') ? 'image/webp' : 'application/gzip') +
     ';base64,' + (await readFile('public/'+file)).toString('base64')
}
const standalone = html
  .replace('</head>',()=>'<script type="text/plain" id="third-party-notices">'+notices+'</script></head>')
  .replace('<link rel="stylesheet" href="./styles.css">', () => '<style>'+styles+'</style>')
  .replace('<script src="./app.js"></script>', () => '<script>window.BUNDLED='+JSON.stringify(media)+';</script><script>'+script.text+'</script>')
await writeFile('校园数字孪生.html', standalone)
console.log('已构建 dist/ 服务版和 校园数字孪生.html 离线版')
