async function loginUser() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    try {
        const res = await fetch("http://127.0.0.1:5000/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ username, password })
        });

        const data = await res.json();

        console.log("RESPONSE:", data); // 🔥 DEBUG

        if (res.ok) {
            alert("Login Success ✅");
        } else {
            alert("Login Failed ❌: " + data.error);
        }

    } catch (err) {
        console.error("ERROR:", err);
        alert("Server not reachable");
    }
}