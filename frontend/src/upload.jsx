import axios from "axios"
function Upload(){
const upload=(e)=>{
let file=e.target.files[0]
let form=new FormData()
form.append(
"file",
file
)
axios.post(
"http://localhost:8000/upload",
form
)
}
return(
<input 
type="file"
onChange={upload}
/>
)
}
export default Upload