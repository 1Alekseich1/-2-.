import {ApiError} from './error'
const base='/api/v1'
interface Tokens {access_token:string;refresh_token:string}
export function clear(){
 sessionStorage.removeItem('access')
 sessionStorage.removeItem('refresh')
}
export async function login(email:string,password:string){
 const pair=await api<Tokens>('/auth/token',{method:'POST',body:new URLSearchParams({username:email,password})})
 sessionStorage.setItem('access',pair.access_token)
 sessionStorage.setItem('refresh',pair.refresh_token)
}
let pending:Promise<boolean>|undefined
async function renew(){
 const refresh_token=sessionStorage.getItem('refresh')
 if(!refresh_token)return false
 try{
  const res=await fetch(base+'/auth/refresh',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({refresh_token})})
  if(!res.ok)return false
  const data=await res.json()
  if(refresh_token!==sessionStorage.getItem('refresh'))return false
  sessionStorage.setItem('access',data.access_token)
  return true
 }catch{return false}
}
export async function api<T>(path:string,init:RequestInit={},again=true):Promise<T>{
 const headers=new Headers(init.headers)
 const token=sessionStorage.getItem('access')
 if(token)headers.set('Authorization','Bearer '+token)
 if(typeof init.body==='string')headers.set('Content-Type','application/json')
 const r=await fetch(base+path,{...init,headers})
 if(r.status===401&&!['/auth/token','/auth/register'].includes(path)){
  if(again){
   pending??=renew().finally(()=>{pending=undefined})
   if(await pending)return api<T>(path,init,false)
  }
  clear()
  if(location.pathname!=='/login')location.replace('/login?next='+encodeURIComponent(location.pathname+location.search))
 }
 if(r.status===204)return undefined as T
 const data=await r.json().catch(()=>({}))
 if(!r.ok){
  const issues=data.details??data.detail
  const message=data.message||(typeof issues==='string'?issues:'Проверьте данные формы')
  throw new ApiError(r.status,message+(data.request_id?' · '+data.request_id:''),Array.isArray(issues)?issues:[])
 }
 return data
}
