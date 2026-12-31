import os
import threading
import webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(BASE_DIR, "newyear.html")
PORT = 8000

HTML = r"""<!DOCTYPE html>
<html lang="bn">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#080817">
<title>Happy New Year 2027</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:Arial,sans-serif;background:#080817;color:#fff;overflow-x:hidden;transition:.3s}
body.light{background:#f4efff;color:#21143b}
#fx{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:0}
nav{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;padding:16px 6%;background:#111027dd;border-bottom:1px solid #ffffff22}
.logo{font-weight:bold;color:#ffd36a}
.nav-actions{display:flex;gap:8px}
.small-btn,.btn{border:1px solid #ffffff35;border-radius:25px;padding:11px 16px;background:#ffffff12;color:white;cursor:pointer}
section{position:relative;z-index:1;text-align:center;padding:65px 6%}
.hero{min-height:650px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.tag{font-size:12px;letter-spacing:3px;color:#ffd36a;border:1px solid #ffd36a66;border-radius:30px;padding:10px 16px}
h1{font-size:clamp(35px,9vw,76px);margin:25px 0 5px;color:#ffe3a0;text-shadow:0 0 25px #ffae35}
.year{font-size:clamp(85px,22vw,155px);font-weight:900;color:#ffd36a;text-shadow:0 0 30px #ff9d00;animation:float 3s ease-in-out infinite}
@keyframes float{50%{transform:translateY(-10px)}}
.subtitle{max-width:600px;color:#c9c4df;line-height:1.8;margin:15px auto}
.actions{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:22px}
.btn{background:linear-gradient(110deg,#ffbd4a,#ff55ae);color:#21102a;border:0;font-weight:bold;padding:14px 20px}
.countdown{display:flex;justify-content:center;flex-wrap:wrap;gap:9px;margin-top:30px}
.time{min-width:68px;padding:13px 8px;border:1px solid #ffffff28;border-radius:14px;background:#ffffff10}
.time b{display:block;font-size:25px;color:#ffd36a}
.time span{font-size:10px;color:#bbb}
.heading{font-size:clamp(27px,6vw,42px);color:#ffd36a;margin-bottom:12px}
.muted{color:#bdb8d8;line-height:1.8}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:15px;max-width:950px;margin:30px auto}
.card{padding:24px;text-align:left;border:1px solid #ffffff25;border-radius:20px;background:#ffffff0d}
.card .emoji{font-size:34px}
.card h3{color:#ffd36a;margin:12px 0}
.card p{font-size:14px;line-height:1.7;color:#c7c2dc}
body.light .card{background:#fff;border-color:#ddd}
body.light .card p,body.light .muted{color:#574d6a}
.panel{max-width:650px;margin:25px auto;padding:28px 18px;border:1px solid #ffd36a55;border-radius:22px;background:linear-gradient(145deg,#251638,#10152c)}
.envelope{font-size:75px;cursor:pointer;margin:10px}
#letter{display:none;color:#ffe6a3;line-height:2;margin-top:20px}
input{display:block;width:100%;padding:14px;margin:10px 0;border:1px solid #ffffff40;border-radius:12px;background:#ffffff12;color:white;font-size:16px}
#result{white-space:pre-line;overflow-wrap:anywhere;color:#ffd36a;line-height:1.8;margin:18px 0}
.quote{max-width:700px;margin:25px auto;padding:28px;background:#ffffff0d;border-left:3px solid #ffd36a;border-radius:12px;color:#ffe2a0;line-height:1.8;font-size:19px}
footer{position:relative;z-index:1;text-align:center;padding:30px 15px;border-top:1px solid #ffffff22;color:#aaa;line-height:2}
@media(max-width:480px){nav{padding:13px 4%}.logo{font-size:13px}.small-btn{padding:9px;font-size:12px}section{padding:50px 5%}}
</style>
</head>
<body>
<canvas id="fx"></canvas>
<nav>
  <div class="logo">✨ NEW YEAR 2027</div>
  <div class="nav-actions">
    <button class="small-btn" onclick="toggleTheme()">🌓 Theme</button>
    <button class="small-btn" id="musicBtn" onclick="toggleMusic()">🔇 Music</button>
  </div>
</nav>

<section class="hero">
  <div class="tag">A NEW BEGINNING</div>
  <h1>HAPPY NEW YEAR</h1>
  <div class="year">2027</div>
  <p class="subtitle">নতুন বছর মানেই নতুন স্বপ্ন, নতুন আশা এবং নতুন সম্ভাবনা।<br>May your year be filled with happiness, success and beautiful memories!</p>
  <div class="actions">
    <button class="btn" onclick="celebrate()">🎆 Celebrate Now</button>
    <button class="btn" onclick="document.getElementById('surprise').scrollIntoView({behavior:'smooth'})">💌 Open Surprise</button>
  </div>
  <div class="countdown" id="countdown">
    <div class="time"><b id="days">00</b><span>DAYS</span></div>
    <div class="time"><b id="hours">00</b><span>HOURS</span></div>
    <div class="time"><b id="minutes">00</b><span>MINUTES</span></div>
    <div class="time"><b id="seconds">00</b><span>SECONDS</span></div>
  </div>
  <p class="muted" style="margin-top:12px">Countdown to January 1, 2027</p>
</section>

<section>
  <h2 class="heading">✨ My Wishes For You</h2>
  <p class="muted">May every moment bring something beautiful.</p>
  <div class="cards">
    <div class="card"><div class="emoji">❤️</div><h3>Love</h3><p>May your life be surrounded by love, kindness and wonderful people.</p></div>
    <div class="card"><div class="emoji">🌟</div><h3>Success</h3><p>May your hard work take you closer to your dreams and goals.</p></div>
    <div class="card"><div class="emoji">😊</div><h3>Happiness</h3><p>May your days be full of smiles, peace and beautiful memories.</p></div>
    <div class="card"><div class="emoji">🌈</div><h3>New Hope</h3><p>May every sunrise bring fresh hope and new opportunities.</p></div>
  </div>
</section>

<section id="surprise">
  <h2 class="heading">💌 A Special Surprise</h2>
  <p class="muted">Tap the envelope to open your secret message.</p>
  <div class="panel">
    <div class="envelope" onclick="openLetter()">💌</div>
    <button class="btn" onclick="openLetter()">OPEN YOUR LETTER ❤️</button>
    <div id="letter">🎉 Happy New Year 2027! 🎉<br><br>নতুন বছর তোমার জীবনে নিয়ে আসুক নতুন স্বপ্ন, অফুরন্ত আনন্দ এবং সাফল্য।<br>তোমার প্রতিটি দিন হোক সুন্দর, প্রতিটি চেষ্টা সফল হোক।<br><br>Always keep smiling! ❤️</div>
  </div>
</section>

<section>
  <h2 class="heading">🎁 Create A Personal Wish</h2>
  <p class="muted">Write names to create a greeting message.</p>
  <div class="panel">
    <input id="sender" maxlength="50" placeholder="Your name">
    <input id="receiver" maxlength="50" placeholder="Receiver's name">
    <button class="btn" onclick="makeWish()">CREATE MY WISH ✨</button>
    <div id="result"></div>
    <div class="actions">
      <button class="small-btn" onclick="copyWish()">📋 Copy</button>
      <button class="small-btn" onclick="shareWish()">📤 Share</button>
    </div>
  </div>
</section>

<section>
  <h2 class="heading">🌙 A Message To Remember</h2>
  <div class="quote">“Every new year is another chance to write a beautiful story. Make 2027 unforgettable!” ✨</div>
  <button class="btn" onclick="celebrate()">🎊 LET'S CELEBRATE!</button>
</section>

<footer>
  <h2 style="color:#ffd36a">HAPPY NEW YEAR 2027 🎆</h2>
  Made with ❤️ and creativity.
</footer>

<script>
function toggleTheme(){document.body.classList.toggle('light')}

function updateCountdown(){
  const target=new Date('2027-01-01T00:00:00').getTime();
  let diff=target-Date.now();
  if(diff<=0){
    document.getElementById('countdown').innerHTML='<h2 style="color:#ffd36a">🎉 HAPPY NEW YEAR 2027! 🎉</h2>';
    return;
  }
  document.getElementById('days').textContent=Math.floor(diff/86400000);
  document.getElementById('hours').textContent=Math.floor(diff%86400000/3600000);
  document.getElementById('minutes').textContent=Math.floor(diff%3600000/60000);
  document.getElementById('seconds').textContent=Math.floor(diff%60000/1000);
}
updateCountdown();
setInterval(updateCountdown,1000);

function openLetter(){
  document.getElementById('letter').style.display='block';
  celebrate();
}

let finalWish='';
function makeWish(){
  const sender=document.getElementById('sender').value.trim();
  const receiver=document.getElementById('receiver').value.trim();
  if(!sender||!receiver){alert('দয়া করে দুটি নামই লিখো।');return;}
  finalWish='Dear '+receiver+',\\n\\nHappy New Year 2027! 🎉❤️\\nনতুন বছর তোমার জীবনে বয়ে আনুক সুখ, শান্তি ও সাফল্য।\\n\\nশুভেচ্ছান্তে, '+sender;
  document.getElementById('result').textContent=finalWish;
}
async function copyWish(){
  if(!finalWish){alert('আগে Wish তৈরি করো।');return;}
  try{await navigator.clipboard.writeText(finalWish);alert('Message copied!');}
  catch(e){alert('Copy সুবিধা পাওয়া যাচ্ছে না। মেসেজটি হাতে কপি করো।');}
}
async function shareWish(){
  if(!finalWish){alert('আগে Wish তৈরি করো।');return;}
  if(navigator.share){
    try{await navigator.share({title:'Happy New Year 2027',text:finalWish});}catch(e){}
  }else{copyWish();}
}

// Canvas fireworks
const canvas=document.getElementById('fx');
const ctx=canvas.getContext('2d');
let W=0,H=0,particles=[];
function resize(){W=canvas.width=window.innerWidth;H=canvas.height=window.innerHeight}
window.addEventListener('resize',resize);resize();

function burst(x,y){
  const colors=['#ffd36a','#ff4caa','#00eaff','#ffffff','#a875ff'];
  for(let i=0;i<55;i++){
    const a=Math.random()*Math.PI*2,s=Math.random()*4+1;
    particles.push({x:x,y:y,vx:Math.cos(a)*s,vy:Math.sin(a)*s,life:65,color:colors[Math.floor(Math.random()*colors.length)]});
  }
}
function celebrate(){burst(Math.random()*W,Math.random()*H*.65);burst(W*.5,H*.35)}
function animate(){
  ctx.clearRect(0,0,W,H);
  particles=particles.filter(p=>p.life>0);
  for(const p of particles){
    p.x+=p.vx;p.y+=p.vy;p.vy+=.035;p.life--;
    ctx.globalAlpha=p.life/65;ctx.fillStyle=p.color;
    ctx.beginPath();ctx.arc(p.x,p.y,2.5,0,Math.PI*2);ctx.fill();
  }
  ctx.globalAlpha=1;requestAnimationFrame(animate);
}
animate();
setInterval(()=>{if(particles.length<300)burst(Math.random()*W,Math.random()*H*.5)},1800);

// Simple original electronic melody; starts only after user taps Music.
let audio=null,musicTimer=null,musicOn=false,noteIndex=0;
function playNote(){
  if(!audio||!musicOn)return;
  const notes=[261.63,329.63,392,523.25,392,329.63];
  const osc=audio.createOscillator(),gain=audio.createGain();
  osc.type='sine';osc.frequency.value=notes[noteIndex++%notes.length];
  gain.gain.setValueAtTime(.0001,audio.currentTime);
  gain.gain.exponentialRampToValueAtTime(.045,audio.currentTime+.06);
  gain.gain.exponentialRampToValueAtTime(.0001,audio.currentTime+.42);
  osc.connect(gain);gain.connect(audio.destination);
  osc.start();osc.stop(audio.currentTime+.45);
}
async function toggleMusic(){
  const AudioClass=window.AudioContext||window.webkitAudioContext;
  if(!AudioClass){alert('এই ব্রাউজারে অডিও সাপোর্ট নেই।');return;}
  if(!audio)audio=new AudioClass();
  if(audio.state==='suspended')await audio.resume();
  musicOn=!musicOn;
  document.getElementById('musicBtn').textContent=musicOn?'🔊 Music ON':'🔇 Music';
  if(musicOn){playNote();musicTimer=setInterval(playNote,500);}
  else{clearInterval(musicTimer);}
}
</script>
</body>
</html>
"""

with open(HTML_PATH, "w", encoding="utf-8") as file:
    file.write(HTML)

class WebsiteHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

try:
    server = HTTPServer(("127.0.0.1", PORT), WebsiteHandler)
except OSError as error:
    print("Server could not start:", error)
    print("Port 8000 may already be in use. Stop the old program and try again.")
    raise SystemExit

url = f"http://127.0.0.1:{PORT}/newyear.html"
print("Website created successfully!")
print("Open this address in Chrome:")
print(url)
print("Keep Pydroid running. Press Stop to close the website server.")

threading.Timer(2, lambda: webbrowser.open(url)).start()
server.serve_forever()
