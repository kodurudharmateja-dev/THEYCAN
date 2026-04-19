const email = document.getElementById("email");
const password = document.getElementById("password");
const emailErr = document.getElementById("emailErr");
const pwdErr = document.getElementById("pwdErr");
const btn = document.getElementById("loginBtn");
const success = document.getElementById("successBanner");

btn.addEventListener("click", () => {
  emailErr.textContent = "";
  pwdErr.textContent = "";

  let valid = true;

  if (!email.value.includes("@")) {
    emailErr.textContent = "Invalid email";
    valid = false;
  }

  if (password.value.length < 6) {
    pwdErr.textContent = "Min 6 characters";
    valid = false;
  }

  if (!valid) return;

  btn.textContent = "Signing in...";
  btn.disabled = true;

  setTimeout(() => {
    success.style.display = "block";
    btn.textContent = "Sign In";
    btn.disabled = false;

    // 👉 redirect after login
    setTimeout(() => {
      window.location.href = "home.html"; // change if needed
    }, 1500);

  }, 1000);
});