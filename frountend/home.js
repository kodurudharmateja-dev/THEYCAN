console.log("JS LOADED");
console.log("Search clicked");
async function search() {
    console.log("Search clicked");

    const query = document.getElementById("searchInput").value;
    console.log("Query:", query);

    const res = await fetch(`http://127.0.0.1:5000/search?q=${query}`);
    console.log("Response:", res);

    const data = await res.json();
    console.log("Data:", data);
}