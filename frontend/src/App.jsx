
import { useState } from "react";
import "./App.css";

function App() {
  const [destination, setDestination] = useState("");
  const [days, setDays] = useState(3);
  const [budget, setBudget] = useState("");
  const [preference, setPreference] = useState("Nature");
  const [itinerary, setItinerary] = useState(null);

  const generateItinerary = async () => {
    if (!destination || !budget) {
      alert("Please enter destination and budget");
      return;
    }

    try {
      const response = await fetch("https://personalized-travel-itinerary-planner-449q.onrender.com/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          destination,
          days: Number(days),
          budget: Number(budget),
          preference
        })
      });

      if (!response.ok) {
        throw new Error("Failed to generate itinerary");
      }

      const data = await response.json();
      setItinerary(data);

    } catch (error) {
      alert("Could not connect to the backend. Please check that FastAPI is running.");
    }
  };

  return (
    <div className="container">
      <h1>Travel Itinerary Planner</h1>
      <p>Plan your next trip easily!</p>

      <div className="form">
        <label>Destination</label>
        <input
          value={destination}
          onChange={(e) => setDestination(e.target.value)}
          placeholder="Enter destination"
        />

        <label>Number of Days</label>
        <input
          type="number"
          min="1"
          max="14"
          value={days}
          onChange={(e) => setDays(e.target.value)}
        />

        <label>Budget (₹)</label>
        <input
          type="number"
          value={budget}
          onChange={(e) => setBudget(e.target.value)}
          placeholder="Enter your budget"
        />

        <label>Travel Preference</label>
        <select
          value={preference}
          onChange={(e) => setPreference(e.target.value)}
        >
          <option>Nature</option>
          <option>Adventure</option>
          <option>Food</option>
          <option>Historical</option>
          <option>Shopping</option>
        </select>

        <button onClick={generateItinerary}>
          Generate Itinerary
        </button>
      </div>

      {itinerary && (
        <div className="result">
          <h2>Your Travel Itinerary</h2>

          {itinerary.itinerary.map((day, index) => (
            <div key={index}>
              <h3>Day {day.day}</h3>
              <ul>
                {day.activities.map((activity, i) => (
                  <li key={i}>{activity}</li>
                ))}
              </ul>
            </div>
          ))}

          <p>Estimated Budget: ₹{itinerary.estimated_budget}</p>
        </div>
      )}
    </div>
  );
}

export default App;
