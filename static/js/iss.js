// Open the non-modal panel and load its latest data when requested.
const issButton = document.getElementById("iss-button");
const issModal = document.getElementById("iss-modal");

issButton.addEventListener("click", () => {
    issModal.show();
    loadIssData();
});

// Fetch the current ISS data from Flask and update the panel.
async function loadIssData() {
    const data = await (await fetch("/api/iss")).json();

    document.getElementById("iss-altitude").textContent =
        Math.round(data.altitude_km) + " km";
    document.getElementById("iss-speed").textContent =
        (Math.round(data.speed_kmh / 100) * 100).toLocaleString("en-US") + " km/h";

    // Intl uses the browser's built-in country names without making a network request.
    const countryCode = data.country_code;
    const countryName =
        typeof countryCode === "string" && /^[A-Z]{2}$/i.test(countryCode)
            ? new Intl.DisplayNames(["en"], { type: "region" }).of(countryCode.toUpperCase())
            : null;

    document.getElementById("iss-country").textContent =
        countryName || "International waters";
}
