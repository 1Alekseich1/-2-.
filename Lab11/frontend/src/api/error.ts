export interface Issue {loc:(string|number)[];msg:string}
export class ApiError extends Error{
 constructor(public status:number,message:string,public details:Issue[]=[]){super(message)}
}
