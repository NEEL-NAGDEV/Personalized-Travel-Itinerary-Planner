
import { useState } from "react";
import "./App.css";

const API_URL =
  "https://personalized-travel-itinerary-planner-449q.onrender.com";

function App() {
  const [destination, setDestination] = useState("");
  const [days, setDays] = useState(3);
  const [budget, setBudget] = useState("");
  const [preference, setPreference] = useState("Nature");

  const [itinerary, setItinerary] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const generateItinerary = async () => {
    const dayCount = Number(days);
    const enteredBudget = Number(budget);

    if (!destination.trim()) {
      setError("Please enter a destination.");
      return;
    }

    if (
      !Number.isInteger(dayCount) ||
      dayCount < 1 ||
      dayCount > 5
    ) {
      setError("Please select between 1 and 5 days.");
      return;
    }

    if (!Number.isFinite(enteredBudget) || enteredBudget <= 0) {
      setError("Please enter a valid budget.");
      return;
    }

    setLoading(true);
    setError("");
    setItinerary(null);

    try {
      const response = await fetch(`${API_URL}/generate`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          destination: destination.trim(),
          days: dayCount,
          budget: enteredBudget,
          preference: preference
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "Unable to generate itinerary."
        );
      }

      setItinerary(data);

    } catch (err) {
      setError(
        err.message ||
        "Unable to connect to the server. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">

      <h1>Travel Itinerary Planner</h1>

      <p>Plan your next trip easily!</p>

      <div className="form">

        <label>Destination</label>

        <input
          type="text"
          value={destination}
          onChange={(e) => setDestination(e.target.value)}
          placeholder="Enter destination"
        />

        <label>Number of Days</label>

        <input
          type="number"
          min="1"
          max="5"
          value={days}
          onChange={(e) => setDays(e.target.value)}
        />

        <label>Your Total Budget (₹)</label>

        <input
          type="number"
          min="1"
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

        <button onClick={generateItinerary} disabled={loading}>
          {loading ? "Generating..." : "Generate Itinerary"}
        </button>

      </div>

      {error && (
        <p className="error">{error}</p>
      )}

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

          <div className="budget-details">
            <p>
              <strong>Your Budget:</strong>{" "}
              ₹{Number(itinerary.budget).toLocaleString("en-IN")}
            </p>

            <p>
              <strong>Budget Category:</strong>{" "}
              {itinerary.budget_category}
            </p>

            <p>{itinerary.budget_guidance}</p>
          </div>

        </div>
      )}

    </div>
  );
}

export default App;
