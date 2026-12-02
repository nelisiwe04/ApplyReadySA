let mode = 'login';
const form = document.getElementById('auth-form');
const errorBox = document.getElementById('form-error');
const submit = document.getElementById('submit-button');

function setMode(next) {
  mode = next;
  const signup = mode === 'signup';
  document.getElementById('auth-eyebrow').textContent = signup ? 'GET STARTED' : 'WELCOME BACK';
  document.getElementById('auth-title').innerHTML = signup ? 'Create your<br>workspace.' : 'Sign in to your<br>workspace.';
  document.getElementById('auth-subtitle').textContent = signup ? 'One account to keep your next steps organized.' : 'Pick up right where you left off.';
  document.getElementById('name-field').hidden = !signup;
  document.getElementById('name').required = signup;
  document.getElementById('password').autocomplete = signup ? 'new-password' : 'current-password';
  document.getElementById('switch-copy').textContent = signup ? 'Already have an account?' : 'New to ApplyReady SA?';
  document.getElementById('switch-mode').textContent = signup ? 'Sign in' : 'Create an account';
  submit.innerHTML = signup ? 'Create account <span>â†’</span>' : 'Sign in <span>â†’</span>';
  errorBox.classList.remove('visible');
  errorBox.textContent = '';
}

document.getElementById('switch-mode').addEventListener('click', () => setMode(mode === 'login' ? 'signup' : 'login'));
form.addEventListener('submit', async event => {
  event.preventDefault();
  errorBox.classList.remove('visible');
  const payload = {email: document.getElementById('email').value.trim(), password: document.getElementById('password').value};
  if (mode === 'signup') payload.name = document.getElementById('name').value.trim();
  submit.disabled = true;
  submit.textContent = mode === 'signup' ? 'Creating accountâ€¦' : 'Signing inâ€¦';
  try {
    const response = await fetch(`/api/${mode}`, {method:'POST',credentials:'same-origin',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || 'Something went wrong. Please try again.');
    window.location.assign('/index.html');
  } catch (error) {
    errorBox.textContent = error.message === 'Failed to fetch' ? 'Could not reach the server. Start ApplyReady SA with the run command in README.md.' : error.message;
    errorBox.classList.add('visible');
    submit.disabled = false;
    submit.innerHTML = mode === 'signup' ? 'Create account <span>â†’</span>' : 'Sign in <span>â†’</span>';
  }
});

fetch('/api/me', {credentials:'same-origin'}).then(r=>r.json()).then(data=>{if(data.user)window.location.replace('/index.html')}).catch(()=>{});

