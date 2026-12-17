import {books} from './data/books.js'
import {select,toggle} from './lib/books.js'
import {restore} from './lib/storage.js'
import {cards,el} from './ui/render.js'
const defaults={q:'',genre:'',available:false,sort:'title',wish:[]}
const state=restore('club3',defaults)
const query=new URLSearchParams(location.search)
if(query.has('q'))state.q=query.get('q')
function render(){
  for(const id of ['q','genre','sort'])el(id).value=state[id]
  el('available').checked=state.available
  const items=select(books,state)
  el('count').textContent='Найдено · '+items.length
  el('total').textContent=state.wish.length
  cards(el('list'),items,state.wish)
  cards(el('wish'),state.wish,state.wish)
  try{localStorage.setItem('club3',JSON.stringify(state))}catch{/* Частный режим */}
}
el('filters').oninput=()=>{
  for(const id of ['q','genre','sort'])state[id]=el(id).value
  state.available=el('available').checked
  render()
}
el('filters').onsubmit=e=>e.preventDefault()
el('filters').onreset=e=>{
  e.preventDefault()
  Object.assign(state,defaults,{wish:state.wish})
  history.replaceState(null,'',location.pathname)
  render()
}
document.addEventListener('click',e=>{
  const book=books.find(b=>b.id===Number(e.target.dataset.id))
  if(book){state.wish=toggle(state.wish,book);render()}
})
render()
