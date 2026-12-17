import {useEffect,useState} from 'react'
export function useLoad<T>(load:(signal:AbortSignal)=>Promise<T>,delay=0){
 const [result,set]=useState<{data?:T;error?:string}>({})
 const [tick,update]=useState(0)
 useEffect(()=>{
  const c=new AbortController()
  set({})
  const timer=setTimeout(async()=>{
   try{const data=await load(c.signal);if(!c.signal.aborted)set({data})}
   catch(e){if(!c.signal.aborted)set({error:e instanceof TypeError?'Нет связи с сервером':(e as Error).message})}
  },delay)
  return ()=>{clearTimeout(timer);c.abort()}
 },[load,delay,tick])
 return {...result,retry:()=>update(t=>t+1)}
}
