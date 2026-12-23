import React, {useState, useEffect} from "react"
import {createRoot} from "react-dom/client"
import "./style.css"

type Hire = {employee_id:string, full_name:string, joining_date:string, department:string}
type Case = {progress:number, status:string, tasks:{task_code:string, system:string, resource:string, state:string}[]}

async function request(url:string, method="GET"){
  const response = await fetch("/api/"+url,{method})
  if (!response.ok) throw Error("Request failed. Check the API and try again.")
  return response.json()
}

function App(){
  const [people,setPeople] = useState<Hire[]>([])
  const [key,setKey] = useState("E001")
  const [data,setData] = useState<Case|null>(null)
  const [error,setError] = useState("")
  const [busy,setBusy] = useState(true)
  const person=people.find(p=>p.employee_id===key)
  async function load(id:string, action=""){
    setBusy(true)
    setError("")
    try {
      setData(await request("cases/"+id+(action==="approve"?"/approve":""),action?"POST":"GET"))
    } catch(e){setError(String(e))}
    finally {setBusy(false)}
  }
  useEffect(()=>{
    request("employees").then(setPeople).catch(e=>setError(String(e)))
    load(key)
  },[])
  return <main>
    <header>NEXORA <small>LOCAL DEMO · SYNTHETIC DATA</small></header>
    <h1>New hire onboarding</h1>
    <label>Choose a hire <select disabled={busy} value={key} onChange={e=>{
      setKey(e.target.value);setData(null);load(e.target.value)
    }}>{people.map(p=><option key={p.employee_id} value={p.employee_id}>{p.employee_id} · {p.full_name}</option>)}</select></label>
    {error && <p role="alert">{error}</p>}
    {person && <article>
      <small>{person.department} · Starts {person.joining_date}</small>
      <h2>{person.full_name}</h2>
      <strong>{data?.status??"Not started"} · {data?.progress??0}%</strong>
      <progress max="100" value={data?.progress??0}/>
      {data?.tasks.map(t=><section key={t.task_code}><span>{t.system} · {t.resource}</span><strong>{t.state}</strong></section>)}
      {!data && <button disabled={busy} onClick={()=>load(key,"start")}>Run mock provisioning</button>}
      {data?.status==="Awaiting HR" && <button disabled={busy} onClick={()=>load(key,"approve")}>Simulate HR approval</button>}
    </article>}
  </main>
}
createRoot(document.getElementById("root")!).render(<App/>)
