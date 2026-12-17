import {createContext,useContext} from 'react'
import type {User} from '../types'
interface Session{user:User|null;setUser:(u:User|null)=>void}
export const AuthContext=createContext<Session>({user:null,setUser:()=>{}})
export const useAuth=()=>useContext(AuthContext)
export const ThemeContext=createContext({dark:false,toggle:()=>{}})
