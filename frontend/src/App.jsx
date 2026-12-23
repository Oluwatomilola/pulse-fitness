import { useState, useEffect } from "react";

//  const MEMBER_ID = 1;

function App() {
  const [classes, setClasses] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [refresh, setRefresh] = useState(false);
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [user, setUser] = useState(null);
  const [bookings, setBookings] = useState([]);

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

  useEffect(() => {
    if (user && user.is_staff) {
      fetch("http://localhost:8000/api/bookings/", { credentials: "include" })
        .then((res) => res.json())
        .then((data) => setBookings(data.bookings || []));
    }
  }, [user, refresh]);

  function handleLogin(e) {
    e.preventDefault();
    fetch("http://localhost:8000/api/login/", {
      method: "POST",
      credentials: "include",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password }),
    })
      .then((res) => res.json())
      .then((data) => {
        if (data.username) {
          setUser(data);
        }
        setMessage(data.message || data.error);
      });
  }

  function bookClass(classId) {
    fetch("http://localhost:8000/api/book/", {
      method: "POST",
      credentials: "include",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ class_id: classId }),
    })
      .then((res) => res.json())
      .then((data) => {
        setMessage(data.message || data.error);
        setRefresh((current) => !current);
      });
  }

  if (loading) return <p>Loading classes...</p>;

  if (error) return <p>{error}</p>;

  return (
    <div>
      <h1>Pulse Fitness Classes</h1>

      {user ? (
        <p>Logged in as {user.username}</p>
      ) : (
        <form onSubmit={handleLogin}>
          <input
            placeholder="Username"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
          />
          <input
            type="password"
            placeholder="Password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />
          <button type="submit">Log in</button>
        </form>
      )}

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

      {user && user.is_staff && (
        <div>
          <h2>Bookings</h2>
          {bookings.map((b) => (
            <p key={b.id}>
              {b.member__name} - {b.gym_class__name}
            </p>
          ))}
        </div>
      )}
    </div>
  );
}

export default App;




