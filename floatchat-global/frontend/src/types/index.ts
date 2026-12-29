export type Query={parameter:string;start?:string;end?:string;south:number;north:number;west:number;east:number;min_pressure:number;max_pressure:number;limit:number};
export type Observation={float_id?:string;profile_id?:string;source_file?:string;profile_index?:number;timestamp?:string;latitude?:number;longitude?:number;pressure_dbar?:number;value?:number;parameter?:string;units?:string};
export type Result={rows:Observation[];returned:number;possibly_truncated:boolean;float_ids?:string[];profile_count?:number};
export type Chart={kind:string;x:string;y:string;reverse_y?:boolean;points:Record<string,unknown>[];truncated?:boolean};
export type ChatReply={session_id:string;answer:string;intent:string;data?:Partial<Result>;visualization?:Chart|null};
export type Message={role:'user'|'assistant';text:string;chart?:Chart|null;truncated?:boolean};
export type SyncStatus={status:string;last_successful_sync?:string};
