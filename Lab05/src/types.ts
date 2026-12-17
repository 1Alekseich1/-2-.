export interface Book {key:string;title:string;author_name?:string[];first_publish_year?:number;cover_i?:number;ratings_average?:number;ebook_access?:string}
export interface Search {docs:Book[];numFound:number}
export interface Details {title:string;description?:string|{value:string}}
export type Order='title'|'new'|'rating'
export interface Filters {q:string;subject:string;sort:Order;only:boolean;page:number}
