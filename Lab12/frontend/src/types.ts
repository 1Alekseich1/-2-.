export interface User {id:number;email:string;role:'member'|'librarian'}
export interface Book {id:number;title:string;author:string;genre:string;isbn:string;year:number;edition_year:number;copies:number;available:number;rating:number}
export interface Page {items:Book[];page:number;size:number;total:number}
export interface Loan {id:number;book_id:number;user_id:number;due:string;returned:string|null}
