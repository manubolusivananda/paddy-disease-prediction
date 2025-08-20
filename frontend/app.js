// 🔹 Use your backend server public IP
const API_BASE = "http://54.151.43.193:5000/api";

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("predict-form");
  const resultBox = document.getElementById("result");
  const recordsTableBody = document.querySelector("#records tbody");

  // Handle form submit
  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const formData = new FormData(form);
    const payload = {
      farmer_name: formData.get("farmer_name"),
      location: formData.get("location"),
      image_url: formData.get("image_url") || "",
      temperature: parseFloat(formData.get("temperature")),
      humidity: parseFloat(formData.get("humidity")),
      rainfall: parseFloat(formData.get("rainfall")),
      nitrogen: parseFloat(formData.get("nitrogen")),
      phosphorus: parseFloat(formData.get("phosphorus")),
      potassium: parseFloat(formData.get("potassium")),
      leaf_wetness: parseFloat(formData.get("leaf_wetness")),
      soil_moisture: parseFloat(formData.get("soil_moisture"))
    };

    try {
      const res = await fetch(`${API_BASE}/predict`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });

      if (!res.ok) throw new Error("Network response was not ok");
      const data = await res.json();

      resultBox.classList.remove("hidden");
      resultBox.innerHTML = `<h3>Prediction Result</h3><p><strong>Disease:</strong> ${data.prediction}</p>`;

      loadRecords(); // refresh table
    } catch (err) {
      console.error("Prediction error:", err);
      alert("Failed to connect to backend. Check if Flask is running.");
    }
  });

  // Load recent predictions
  async function loadRecords() {
    try {
      const res = await fetch(`${API_BASE}/records`);
      if (!res.ok) throw new Error("Failed to fetch records");

      const rows = await res.json();
      recordsTableBody.innerHTML = "";

      if (!rows.length) {
        recordsTableBody.innerHTML = "<tr><td colspan='8'>No records yet</td></tr>";
        return;
      }

      rows.forEach(r => {
        const tr = document.createElement("tr");
        tr.innerHTML = `
          <td>${r.id}</td>
          <td>${new Date(r.ts).toLocaleString()}</td>
          <td>${r.farmer_name}</td>
          <td>${r.location}</td>
          <td>${r.predicted_disease}</td>
          <td>${r.temperature}</td>
          <td>${r.humidity}</td>
          <td>${r.rainfall}</td>
        `;
        recordsTableBody.appendChild(tr);
      });
    } catch (err) {
      console.error("Error loading records:", err);
    }
  }

  document.getElementById("refresh").addEventListener("click", loadRecords);
  loadRecords(); // initial load
});

