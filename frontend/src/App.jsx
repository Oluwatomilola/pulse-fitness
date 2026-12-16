import { useState, useEffect } from "react";

 

function App() {

 const [classes, setClasses] = useState([]);

 const [loading, setLoading] = useState(true);

 const [error, setError] = useState("");

 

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

 }, []);

 

 if (loading) return <p>Loading classes...</p>;

 if (error) return <p>{error}</p>;

 

 return (

 <div>

 <h1>Pulse Fitness Classes</h1>

 {classes.map((c) => (

 <div key={c.id}>

 <h2>{c.name}</h2>

 <p>{c.day}</p>

 {c.spots === 0 ? <p>Full</p> : <p>{c.spots} spots left</p>}

 </div>

 ))}

 </div>

 );

}

 

export default App;




