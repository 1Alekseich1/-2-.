import {details,search} from './api/books.js'
import {toggle} from './lib/books.js'
import {restore} from './lib/storage.js'
import {cards,node,el} from './ui/render.js'
const filters=el('filters')
const state=restore('club4',{q:'Verne',genre:'',available:false,sort:'title',wish:[]})
let controller,timer
state.page=1
function render(){
  const list=el('list')
  list.replaceChildren()
  el('count').textContent={loading:'Ищем…',empty:'Нет результатов. Измените запрос (от 2 символов).',
    error:state.message,success:filters?'Найдено · '+state.total:state.detail?.[0]}[state.status]
  if(state.status==='error'){
    const retry=node('button','Повторить')
    retry.onclick=()=>schedule(0)
    list.append(retry)
  }
  if(!filters){
    if(state.status==='success')list.append(node('h2',state.detail[1]||'Автор не указан'),node('p',state.detail[2]))
    return
  }
  el('pager').hidden=state.status!=='success'
  if(state.status==='success')cards(list,state.items,state.wish)
  el('page').textContent=state.page
  el('prev').disabled=state.page===1
  el('next').disabled=state.page*20>=state.total
  cards(el('wish'),state.wish,state.wish)
  el('total').textContent=state.wish.length
  try{localStorage.setItem('club4',JSON.stringify(state))}catch{/* Хранилище отключено */}
}
function schedule(delay){
  clearTimeout(timer)
  controller?.abort()
  controller=new AbortController()
  const {signal}=controller
  state.status=filters&&state.q.trim().length<2?'empty':'loading'
  render()
  if(state.status==='empty')return
  timer=setTimeout(async()=>{
    try{
      if(filters)Object.assign(state,await search(state,signal))
      else state.detail=await details(new URLSearchParams(location.search).get('id')||'/works/OL45804W',signal)
      state.status=filters&&!state.items.length?'empty':'success'
    }catch(e){
      if(e.name!=='AbortError'){state.status='error';state.message=e.message}
    }finally{if(!signal.aborted)render()}
  },delay)
}
if(filters){
  for(const id of ['q','genre','sort'])el(id).value=state[id]
  el('available').checked=state.available
  filters.oninput=()=>{
    for(const id of ['q','genre','sort'])state[id]=el(id).value
    state.available=el('available').checked
    state.page=1
    schedule(350)
  }
  filters.onreset=()=>queueMicrotask(filters.oninput)
  filters.onsubmit=e=>{e.preventDefault();schedule(0)}
  el('prev').onclick=()=>{state.page--;schedule(0)}
  el('next').onclick=()=>{state.page++;schedule(0)}
  document.addEventListener('click',e=>{
    const b=[...state.wish,...(state.items||[])].find(b=>b.id===e.target.dataset.id)
    if(b){state.wish=toggle(state.wish,b);render()}
  })
}
schedule(0)
