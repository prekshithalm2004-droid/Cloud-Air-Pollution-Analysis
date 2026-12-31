
const API_URL = "http://127.0.0.1:5000";

// =====================================
// 1. Load Dashboard Summary
// =====================================

async function loadDashboard() {
    try {
        const response = await fetch(`${API_URL}/api/dataset-summary`);

        if (!response.ok) {
            throw new Error("Unable to load dataset");
        }

        const data = await response.json();

        document.getElementById("totalRecords").textContent =
            data.total_records;

        document.getElementById("totalCities").textContent =
            data.cities.length;

        document.getElementById("totalPollutants").textContent =
            data.pollutants.length;

        document.getElementById("datasetStatus").textContent =
            `Dataset Status: ${data.dataset_type}`;

    } catch (error) {
        document.getElementById("datasetStatus").textContent =
            "Backend connection failed. Please start Flask.";

        console.error(error);
    }
}


// =====================================
// 2. PM2.5 Prediction
// =====================================

async function predictPM25() {

    const result = document.getElementById("predictionResult");

    const values = {
        city: document.getElementById("city").value,
        Previous_PM2_5: document.getElementById("pm25").value,
        Previous_PM10: document.getElementById("pm10").value,
        Previous_CO: document.getElementById("co").value,
        Previous_NO2: document.getElementById("no2").value,
        Previous_SO2: document.getElementById("so2").value,
        Previous_O3: document.getElementById("o3").value
    };

    const fields = [
        "Previous_PM2_5",
        "Previous_PM10",
        "Previous_CO",
        "Previous_NO2",
        "Previous_SO2",
        "Previous_O3"
    ];

    for (const field of fields) {

        if (
            values[field].trim() === "" ||
            !Number.isFinite(Number(values[field])) ||
            Number(values[field]) < 0
        ) {
            result.textContent =
                "Please enter all six valid non-negative pollutant readings.";

            return;
        }

        values[field] = Number(values[field]);
    }

    result.textContent = "Predicting...";

    try {

        const response = await fetch(`${API_URL}/api/predict-pm25`, {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(values)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Prediction failed");
        }

        result.textContent =
            `Predicted PM2.5: ${data.predicted_value} ${data.unit}`;

    } catch (error) {

        result.textContent = error.message;

        console.error(error);
    }
}


// =====================================
// 3. Load City-wise Pollution Chart
// =====================================

async function loadPollutionChart() {

    const chartStatus = document.getElementById("chartStatus");

    try {

        const response = await fetch(`${API_URL}/api/city-analysis`);

        if (!response.ok) {
            throw new Error("Unable to load city analysis");
        }

        const result = await response.json();

        const cities = result.data;
        // Populate detailed pollution statistics table
const tableBody = document.getElementById("pollutionTableBody");

tableBody.innerHTML = "";

cities.forEach(city => {

    const row = document.createElement("tr");

    row.innerHTML = `
        <td>${city.City}</td>
        <td>${Number(city.Average_PM2_5).toFixed(2)}</td>
        <td>${Number(city.Average_PM10).toFixed(2)}</td>
        <td>${Number(city.Average_NO2).toFixed(2)}</td>
        <td>${Number(city.Average_SO2).toFixed(2)}</td>
        <td>${Number(city.Average_CO).toFixed(2)}</td>
        <td>${Number(city.Average_O3).toFixed(2)}</td>
    `;

    tableBody.appendChild(row);
});

        chartStatus.textContent = "";

        new Chart(document.getElementById("pollutionChart"), {

            type: "bar",

            data: {

                labels: cities.map(item => item.City),

                datasets: [

                    {
                        label: "Average PM2.5",
                        data: cities.map(item => item.Average_PM2_5)
                    },

                    {
                        label: "Average PM10",
                        data: cities.map(item => item.Average_PM10)
                    }

                ]

            },

            options: {

                responsive: true,

                maintainAspectRatio: false,

                plugins: {

                    legend: {
                        position: "top"
                    },

                    title: {
                        display: true,
                        text: "City-wise Average Air Pollution"
                    }

                },

                scales: {

                    y: {
                        beginAtZero: true,

                        title: {
                            display: true,
                            text: "Average Concentration (µg/m³)"
                        }

                    }

                }

            }

        });

    } catch (error) {

        chartStatus.textContent =
            "Unable to load pollution chart. Check backend connection.";

        console.error(error);
    }
}


// =====================================
// 4. Connect Prediction Button
// =====================================

document.getElementById("predictButton")
    .addEventListener("click", predictPM25);


// =====================================
// 5. Start Dashboard
// =====================================

loadDashboard();

loadPollutionChart();

// =====================================
// 6. AQI Category Demonstration
// =====================================

async function calculateAQI() {

    const input = document.getElementById("aqiValue");
    const result = document.getElementById("aqiResult");

    const value = input.value;

    if (
        value.trim() === "" ||
        !Number.isFinite(Number(value)) ||
        Number(value) < 0
    ) {
        result.textContent = "Please enter a valid non-negative value.";
        return;
    }

    result.textContent = "Calculating...";

    try {

        const response = await fetch(`${API_URL}/api/aqi-category`, {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                pm25_sub_index: Number(value)
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "AQI calculation failed");
        }

        result.textContent =
            `AQI: ${data.aqi} | Category: ${data.category}`;

    } catch (error) {

        result.textContent = error.message;
        console.error(error);
    }
}


// Connect AQI button
document.getElementById("aqiButton")
    .addEventListener("click", calculateAQI);

