// Run locally only in a private scratch directory with the pinned package.
import fs from 'node:fs'
import {Dwg_File_Type,LibreDwg} from '@mlightcad/libredwg-web'
const reader=await LibreDwg.create('./node_modules/@mlightcad/libredwg-web/wasm/')
const data=reader.dwg_read_data(new Uint8Array(fs.readFileSync(process.argv[2])).buffer,Dwg_File_Type.DWG)
if (!data) throw Error('DWG read failed')
fs.writeFileSync('private-db.json',JSON.stringify(reader.convert(data)),{flag:'wx',mode:0o600})
