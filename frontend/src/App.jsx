import { useState, useEffect } from "react";

 const MEMBER_ID = 1;

function App() {
 const [classes, setClasses] = useState([]);
 const [loading, setLoading] = useState(true);
 const [error, setError] = useState("");
 const [message, setMessage] = useState("");
 const [refresh, setRefresh] = useState(false);
 
 useEffect(() => {

 fetch("http://localhost:8000/api/classes/")

 .then((res) => {

 if (!res.ok) throw new Error("Server replied " + res.status);

 return res.json();

 })

 .then((data) => {

 setClasses(data.classes);

 setLoading(false);

 })

 .catch(() => {

 setError("Could not load classes. Is Django running?");

 setLoading(false);

 });

 }, [refresh]);

 
 function bookClass(classId) {
  fetch("http://localhost:8000/api/book", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify ({ member_id: MEMBER_ID, class_id: classId}),
  })
  .then((res) => res.json())
  .then((data) => {
    setMessage(data.message || data.error);
    setRefresh(refresh + 1);
  });
 }
 if (loading) return <p>Loading classes...</p>;

 if (error) return <p>{error}</p>;

 

 return (

 <div>

 <h1>Pulse Fitness Classes</h1>
 {message && <p>{message}</p>}

 {classes.map((c) => (

 <div key={c.id}>

 <h2>{c.name}</h2>

 <p>{c.day}</p>

 {c.spots === 0 ? (
    <p>Full</p>
  ) : (
    <>
     <p>{c.spots} spots left</p>
     <button onClick={() => bookClass(c.id)}>Book</button>
     </>
  )}

 </div>

 ))}

 </div>

 );

}

 

export default App;




