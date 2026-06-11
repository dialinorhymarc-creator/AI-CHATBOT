with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write("""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>NeuraChat</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.7.2/socket.io.min.js"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
:root{--bg:#0a0a0f;--surface:#111118;--surface2:#1a1a26;--surface3:#22223a;--border:#2a2a45;--border2:#353555;--accent:#7c6aff;--accent2:#a78bfa;--accent3:#6d28d9;--text:#f0f0ff;--text2:#a0a0c0;--text3:#606080;--green:#00e676;--red:#ff5252}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Inter,sans-serif;background:var(--bg);color:var(--text);height:100vh;display:flex;align-items:center;justify-content:center;background-image:radial-gradient(ellipse at 20% 50%,rgba(124,106,255,.08) 0%,transparent 60%),radial-gradient(ellipse at 80% 20%,rgba(167,139,250,.06) 0%,transparent 50%)}
.app{width:100%;max-width:820px;height:96vh;display:flex;border-radius:24px;overflow:hidden;border:1px solid var(--border);box-shadow:0 8px 32px rgba(0,0,0,.4),0 0 0 1px rgba(124,106,255,.1)}
.sidebar{width:240px;background:var(--surface);border-right:1px solid var(--border);display:flex;flex-direction:column;flex-shrink:0}
.sidebar-header{padding:22px 18px 14px;border-bottom:1px solid var(--border)}
.logo{display:flex;align-items:center;gap:10px;margin-bottom:3px}
.logo-icon{width:34px;height:34px;background:linear-gradient(135deg,var(--accent),var(--accent2));border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:16px}
.logo-text{font-size:15px;font-weight:600}
.logo-sub{font-size:10px;color:var(--text3);margin-left:44px}
.sidebar-section{padding:14px 18px 6px;font-size:10px;font-weight:600;color:var(--text3);letter-spacing:1.2px;text-transform:uppercase}
.room-item{margin:2px 8px;padding:9px 12px;border-radius:10px;cursor:pointer;display:flex;align-items:center;gap:9px;transition:all .2s}
.room-item.active{background:rgba(124,106,255,.15);border:1px solid rgba(124,106,255,.25)}
.room-item:hover:not(.active){background:var(--surface2)}
.room-dot{width:7px;height:7px;border-radius:50%;flex-shrink:0}
.room-name{font-size:13px;font-weight:500}
.room-badge{font-size:10px;color:var(--text3);margin-left:auto;background:var(--surface3);padding:2px 6px;border-radius:20px}
.sidebar-footer{margin-top:auto;padding:14px 18px;border-top:1px solid var(--border)}
.user-profile{display:flex;align-items:center;gap:9px}
.avatar{width:32px;height:32px;border-radius:9px;background:linear-gradient(135deg,var(--accent3),var(--accent));display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:600;color:#fff;flex-shrink:0}
.user-name-display{font-size:13px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.user-status{font-size:11px;color:var(--green);display:flex;align-items:center;gap:4px;margin-top:1px}
.user-status::before{content:"";width:5px;height:5px;border-radius:50%;background:var(--green);display:inline-block}
.main{flex:1;display:flex;flex-direction:column;background:var(--surface);min-width:0}
.chat-header{padding:14px 22px;border-bottom:1px solid var(--border);display:flex;align-items:center;gap:12px}
.header-avatar{width:36px;height:36px;border-radius:11px;background:linear-gradient(135deg,var(--accent),var(--accent2));display:flex;align-items:center;justify-content:center;font-size:17px;flex-shrink:0}
.header-name{font-size:14px;font-weight:600}
.header-status{font-size:11px;color:var(--text3);display:flex;align-items:center;gap:5px;margin-top:1px}
.status-dot{width:6px;height:6px;border-radius:50%;background:var(--green);box-shadow:0 0 6px var(--green);animation:pulse 2s infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.5}}
.icon-btn{width:32px;height:32px;border-radius:8px;border:1px solid var(--border);background:var(--surface2);color:var(--text2);cursor:pointer;display:flex;align-items:center;justify-content:center;font-size:14px;transition:all .2s;margin-left:auto}
.icon-btn:hover{background:var(--surface3);color:var(--text)}
.messages{flex:1;overflow-y:auto;padding:20px 18px;display:flex;flex-direction:column;gap:4px;scroll-behavior:smooth}
.messages::-webkit-scrollbar{width:3px}
.messages::-webkit-scrollbar-thumb{background:var(--border);border-radius:4px}
.msg-group{display:flex;flex-direction:column;gap:2px;margin-bottom:6px}
.msg-group.user{align-items:flex-end}
.msg-group.ai{align-items:flex-start}
.msg-meta{display:flex;align-items:center;gap:7px;padding:0 4px;margin-bottom:3px}
.msg-group.user .msg-meta{flex-direction:row-reverse}
.msg-avatar{width:24px;height:24px;border-radius:7px;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:600;flex-shrink:0}
.msg-avatar.u{background:linear-gradient(135deg,var(--accent3),var(--accent));color:#fff}
.msg-avatar.a{background:linear-gradient(135deg,#1a1a40,#2a2a60);border:1px solid var(--border2)}
.msg-sender{font-size:11px;color:var(--text3)}
.msg-time{font-size:10px;color:var(--text3)}
.bubble{padding:10px 14px;border-radius:14px;font-size:13.5px;line-height:1.6;max-width:78%;word-wrap:break-word}
.msg-group.user .bubble{background:linear-gradient(135deg,var(--accent),var(--accent2));color:#fff;border-bottom-right-radius:3px;box-shadow:0 4px 14px rgba(124,106,255,.3)}
.msg-group.ai .bubble{background:var(--surface2);color:var(--text);border:1px solid var(--border);border-bottom-left-radius:3px}
.typing-wrap{display:none;align-items:center;gap:9px;margin-bottom:6px}
.typing-av{width:24px;height:24px;border-radius:7px;background:linear-gradient(135deg,#1a1a40,#2a2a60);border:1px solid var(--border2);display:flex;align-items:center;justify-content:center;font-size:11px}
.typing-bubble{background:var(--surface2);border:1px solid var(--border);border-radius:14px;border-bottom-left-radius:3px;padding:11px 14px;display:flex;gap:4px;align-items:center}
.dot{width:5px;height:5px;border-radius:50%;background:var(--text3);animation:bounce 1.2s infinite}
.dot:nth-child(2){animation-delay:.2s}.dot:nth-child(3){animation-delay:.4s}
@keyframes bounce{0%,60%,100%{transform:translateY(0)}30%{transform:translateY(-5px)}}
.divider{display:flex;align-items:center;gap:10px;margin:14px 0;color:var(--text3);font-size:10px}
.divider::before,.divider::after{content:"";flex:1;height:1px;background:var(--border)}
.welcome{text-align:center;padding:28px 16px;color:var(--text3)}
.welcome .icon{font-size:36px;margin-bottom:10px}
.welcome h3{font-size:15px;color:var(--text2);margin-bottom:5px;font-weight:500}
.welcome p{font-size:12px;line-height:1.6}
.input-area{padding:14px 18px;border-top:1px solid var(--border)}
.username-row{display:flex;align-items:center;gap:8px;margin-bottom:9px}
.username-row label{font-size:11px;color:var(--text3);white-space:nowrap}
#usernameInput{background:var(--surface3);border:1px solid var(--border);border-radius:8px;padding:5px 10px;color:var(--text);font-size:12px;outline:none;width:130px;font-family:Inter,sans-serif}
#usernameInput:focus{border-color:rgba(124,106,255,.5)}
.conn-badge{margin-left:auto;font-size:11px;padding:3px 9px;border-radius:20px;font-weight:500}
.online{background:rgba(0,230,118,.1);color:var(--green);border:1px solid rgba(0,230,118,.2)}
.offline{background:rgba(255,82,82,.1);color:var(--red);border:1px solid rgba(255,82,82,.2)}
.input-box{background:var(--surface2);border:1px solid var(--border);border-radius:14px;padding:3px 3px 3px 14px;display:flex;align-items:flex-end;gap:7px;transition:border-color .2s}
.input-box:focus-within{border-color:rgba(124,106,255,.5);box-shadow:0 0 0 3px rgba(124,106,255,.07)}
#msgInput{flex:1;background:transparent;border:none;outline:none;color:var(--text);font-size:13.5px;font-family:Inter,sans-serif;resize:none;min-height:38px;max-height:110px;padding:9px 0;line-height:1.5}
#msgInput::placeholder{color:var(--text3)}
.send-btn{width:38px;height:38px;border-radius:11px;background:linear-gradient(135deg,var(--accent),var(--accent2));border:none;color:#fff;cursor:pointer;display:flex;align-items:center;justify-content:center;flex-shrink:0;transition:all .2s;font-size:15px}
.send-btn:hover{transform:scale(1.06);box-shadow:0 4px 14px rgba(124,106,255,.4)}
.send-btn:active{transform:scale(0.97)}
.send-btn:disabled{opacity:.4;cursor:not-allowed;transform:none}
.hint{font-size:10px;color:var(--text3);text-align:center;margin-top:7px}
</style>
</head>
<body>
<div class="app">
<div class="sidebar">
<div class="sidebar-header">
<div class="logo"><div class="logo-icon">✦</div><span class="logo-text">NeuraChat</span></div>
<div class="logo-sub">Powered by LLaMA 3.1</div>
</div>
<div class="sidebar-section">Rooms</div>
<div class="room-item active"><div class="room-dot" style="background:var(--accent);box-shadow:0 0 7px var(--accent)"></div><span class="room-name"># general</span><span class="room-badge">AI</span></div>
<div class="room-item"><div class="room-dot" style="background:#a78bfa;box-shadow:0 0 7px #a78bfa"></div><span class="room-name"># random</span></div>
<div class="room-item"><div class="room-dot" style="background:#34d399;box-shadow:0 0 7px #34d399"></div><span class="room-name"># help</span></div>
<div class="sidebar-footer">
<div class="user-profile">
<div class="avatar" id="sidebarAvatar">U</div>
<div><div class="user-name-display" id="sidebarName">User</div><div class="user-status">Online</div></div>
</div>
</div>
</div>
<div class="main">
<div class="chat-header">
<div class="header-avatar">🤖</div>
<div style="flex:1"><div class="header-name">AI Assistant</div><div class="header-status"><div class="status-dot" id="statusDot"></div><span id="statusText">Connecting...</span></div></div>
<button class="icon-btn" onclick="clearChat()" title="Clear">🗑</button>
</div>
<div class="messages" id="messages">
<div class="welcome"><div class="icon">✦</div><h3>Welcome to NeuraChat</h3><p>Ask me anything. I reply in real time.</p></div>
<div class="divider">Today</div>
<div class="typing-wrap" id="typingWrap"><div class="typing-av">🤖</div><div class="typing-bubble"><div class="dot"></div><div class="dot"></div><div class="dot"></div></div></div>
</div>
<div class="input-area">
<div class="username-row">
<label>Name:</label>
<input type="text" id="usernameInput" maxlength="20" placeholder="Your name" value="User">
<div class="conn-badge online" id="connBadge">&#9679; Connected</div>
</div>
<div class="input-box">
<textarea id="msgInput" placeholder="Message AI Assistant..."></textarea>
<button class="send-btn" id="sendBtn">&#10148;</button>
</div>
<div class="hint">Enter to send &nbsp;&middot;&nbsp; Shift+Enter for new line</div>
</div>
</div>
</div>
<script>
const socket=io(),messages=document.getElementById("messages"),msgInput=document.getElementById("msgInput"),sendBtn=document.getElementById("sendBtn"),usernameInput=document.getElementById("usernameInput"),typingWrap=document.getElementById("typingWrap"),statusDot=document.getElementById("statusDot"),statusText=document.getElementById("statusText"),connBadge=document.getElementById("connBadge"),sidebarAvatar=document.getElementById("sidebarAvatar"),sidebarName=document.getElementById("sidebarName");
function getTime(){return new Date().toLocaleTimeString([],{hour:"2-digit",minute:"2-digit"})}
function getInitial(n){return(n||"U").trim().charAt(0).toUpperCase()}
function scrollBottom(){messages.scrollTop=messages.scrollHeight}
function clearChat(){const w=messages.querySelector(".welcome"),d=messages.querySelector(".divider");messages.innerHTML="";if(w)messages.appendChild(w);const nd=document.createElement("div");nd.className="divider";nd.textContent="Today";messages.appendChild(nd);messages.appendChild(typingWrap)}
function addMessage(sender,text,type){const g=document.createElement("div");g.className="msg-group "+type;const meta=document.createElement("div");meta.className="msg-meta";const av=document.createElement("div");av.className="msg-avatar "+(type==="user"?"u":"a");av.textContent=type==="user"?getInitial(sender):"🤖";const sn=document.createElement("span");sn.className="msg-sender";sn.textContent=sender;const tl=document.createElement("span");tl.className="msg-time";tl.textContent=getTime();meta.appendChild(av);meta.appendChild(sn);meta.appendChild(tl);const b=document.createElement("div");b.className="bubble";b.textContent=text;g.appendChild(meta);g.appendChild(b);messages.insertBefore(g,typingWrap);scrollBottom()}
usernameInput.addEventListener("input",()=>{const v=usernameInput.value.trim()||"User";sidebarAvatar.textContent=getInitial(v);sidebarName.textContent=v});
socket.on("connect",()=>{statusDot.style.background="var(--green)";statusDot.style.boxShadow="0 0 6px var(--green)";statusText.textContent="Online · LLaMA 3.1";connBadge.className="conn-badge online";connBadge.textContent="● Connected";sendBtn.disabled=false});
socket.on("disconnect",()=>{statusDot.style.background="var(--red)";statusDot.style.boxShadow="0 0 6px var(--red)";statusText.textContent="Disconnected";connBadge.className="conn-badge offline";connBadge.textContent="● Offline";sendBtn.disabled=true});
socket.on("user_message",(data)=>{const isMe=data.username===usernameInput.value.trim();addMessage(isMe?"You":data.username,data.message,isMe?"user":"ai")});
socket.on("ai_message",(data)=>{typingWrap.style.display="none";addMessage("AI Assistant",data.message,"ai")});
function sendMessage(){const msg=msgInput.value.trim(),user=usernameInput.value.trim()||"User";if(!msg)return;typingWrap.style.display="flex";scrollBottom();socket.emit("user_message",{message:msg,username:user});msgInput.value="";msgInput.style.height="auto";sendBtn.disabled=true;setTimeout(()=>{sendBtn.disabled=false},1000)}
sendBtn.addEventListener("click",sendMessage);
msgInput.addEventListener("keydown",(e)=>{if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();sendMessage()}});
msgInput.addEventListener("input",()=>{msgInput.style.height="auto";msgInput.style.height=msgInput.scrollHeight+"px"});
</script>
</body>
</html>""")
print("Done! File written successfully.")