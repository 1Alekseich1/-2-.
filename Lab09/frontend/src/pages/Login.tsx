import {useState,type FormEvent} from 'react'
import {useNavigate,useLocation} from 'react-router-dom'
import {useAuth} from '../shared/session'
import {api,login} from '../api/client'
import type {User} from '../types'
export function Login(){
 const {setUser}=useAuth(),go=useNavigate(),loc=useLocation()
 const [reg,toggle]=useState(false),[error,show]=useState(''),[busy,set]=useState(false)
 async function submit(e:FormEvent<HTMLFormElement>){
  e.preventDefault()
  const form=new FormData(e.currentTarget)
  const email=String(form.get('email')),password=String(form.get('password'))
  set(true);show('')
  try{
   if(reg)await api('/auth/register',{method:'POST',body:JSON.stringify({email,password})})
   await login(email,password)
   setUser(await api<User>('/auth/me'))
   const next=loc.state?.from||new URLSearchParams(loc.search).get('next')||'/books'
   go(/^\/(books|loans|wishlist)([/?]|$)/.test(next)?next:'/books',{replace:true})
  }catch(err){show((err as Error).message)}finally{set(false)}
 }
 return <form onSubmit={submit}><h1>{reg?'Регистрация':'Вход'}</h1>
 <label className="field">E-mail<input type="email" name="email" autoComplete="username" required/></label>
 <label className="field">Пароль · от 8 символов, буквы и цифры<input type="password" name="password" minLength={8} autoComplete={reg?'new-password':'current-password'} required/></label>
 {error&&<p role="alert">{error}</p>}
 <button disabled={busy}>{reg?'Создать аккаунт':'Войти'}</button>
 <button disabled={busy} type="button" onClick={()=>{toggle(!reg);show('')}}>{reg?'Уже есть аккаунт':'Регистрация'}</button></form>
}
