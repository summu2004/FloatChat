import {json} from './api'; import type {ChatReply} from '../types'; export const sendChat=(question:string,session_id?:string)=>json<ChatReply>('/chat',{question,session_id});
