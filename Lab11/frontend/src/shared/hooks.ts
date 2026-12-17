import {useState,useEffect,useCallback} from 'react'
import {api} from '../api/client'
import {useLoad} from '../lib/useLoad'
import type {Page} from '../types'
export function useDebounce(value:string){
 const [text,set]=useState(value)
 useEffect(()=>{const t=setTimeout(()=>set(value),350);return ()=>clearTimeout(t)},[value])
 return text
}
export function useFetch<T>(url:string){
 return useLoad(useCallback((signal:AbortSignal)=>api<T>(url,{signal}),[url]))
}
export function useBooks(query:string){
 return useFetch<Page>('/books?'+useDebounce(query))
}
