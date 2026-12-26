import streamlit as st
from urllib.parse import quote
import html

# Personaliza la dedicatoria aquí. Para evitar publicar el número en GitHub,
# configúralo en Settings > Secrets de Streamlit Cloud.
DE = 'Michael'
PARA = 'Mi niña'
st.set_page_config(page_title='Una cosita para ti ♡', page_icon='💌', layout='centered')
try:
    PHONE = str(st.secrets.get('WHATSAPP_NUMBER', '')).strip().lstrip('+')
except Exception:
    PHONE = ''

st.markdown('''<style>
.stApp {background:radial-gradient(ellipse at 15% 0%,#ffdee5 0%,transparent 55%),linear-gradient(135deg,#fff8f1,#f7e7f1);color:#50283e;}
[data-testid="stHeader"]{background:transparent}.block-container{max-width:680px;padding-top:2rem;padding-bottom:3rem;}
h1,h2,h3{font-family:Georgia,serif!important;color:#793c55!important;line-height:1.15!important}p,label{color:#50283e!important;}
.hero{text-align:center;padding:20px 8px 12px}.hero h1{font-size:clamp(33px,7vw,55px);margin:10px 0}.tiny{letter-spacing:3px;font-size:11px;color:#a45c78;text-transform:uppercase}.heart{display:inline-block;font-size:60px;color:#c86d8a;animation:pulse 2s infinite}.letter{background:#fffdfa;border:1px solid #eed6de;border-radius:24px;padding:25px;margin:14px 0;box-shadow:0 12px 35px #9d557815}.letter p{line-height:1.8;font-size:17px;margin:0 0 13px}.letter p:last-child{margin:0}.ticket{border:2px dashed #dca0b3;border-radius:20px;padding:20px;text-align:center;background:#fffaf8;margin-top:14px}.ticket .emoji{font-size:43px}.ticket h3{margin:8px 0}.ticket small{color:#98617a;letter-spacing:2px}.signature{text-align:right;font-family:Georgia,serif;font-style:italic;color:#a45c78;margin:15px}.stButton button,.stLinkButton a,.stDownloadButton button{border-radius:16px!important;min-height:46px;border:1px solid #e4b0c1!important;background:#fff8f8!important;color:#793c55!important;font-weight:600}.stButton button[kind="primary"]{background:#ad5274!important;color:white!important}.stButton button[kind="primary"] p{color:white!important}.stButton button:hover,.stLinkButton a:hover{border-color:#ad5274!important}.stCaption p{color:#98617a!important}#MainMenu,footer{visibility:hidden}@keyframes pulse{50%{transform:scale(1.12)}}@media(prefers-reduced-motion:reduce){.heart{animation:none}}
</style>''',unsafe_allow_html=True)

for k,v in {'page':0,'answer':'','chosen':[],'surprise':False}.items():
    if k not in st.session_state: st.session_state[k]=v

def go(n): st.session_state.page=n

def letter(*paras):
    st.markdown('<div class="letter">'+''.join('<p>'+html.escape(p)+'</p>' for p in paras)+'</div>',unsafe_allow_html=True)

def hero(title,emoji='♡',small=''):
    st.markdown(f'<div class="hero"><div class="tiny">{html.escape(small)}</div><div class="heart">{emoji}</div><h1>{html.escape(title)}</h1></div>',unsafe_allow_html=True)

def next_button(n,label):
    st.button(label,type='primary',use_container_width=True,on_click=go,args=(n,))

def whatsapp(label,msg):
    if PHONE.isdigit() and 8<=len(PHONE)<=15:
        st.link_button(label, 'https://wa.me/'+PHONE+'?text='+quote(msg,safe=''),use_container_width=True)
    else:
        st.caption('WhatsApp aún no está configurado. Puedes copiar el mensaje y enviarlo personalmente.')
        st.code(msg,language=None)

def answer(a):
    st.session_state.answer=a
    st.session_state.page=6

coupons=[('🫂','Un abrazo larguito','De esos en los que no tenemos apuro por soltarnos.'),('💋','Muchos besitos','Para cuando estemos juntitos y los dos tengamos ganas.'),('🍕','Una salida a comer','Tú eliges qué se nos antoja y organizamos la salida.'),('🌹','Una cita sorpresa','Yo preparo un plan bonito para los dos.'),('🍿','Película y apapachos','Una película, algo rico y tiempo para nosotros.'),('🎁','Un detallito especial','Un regalito pensado especialmente para ti.'),('📸','Fotitos juntos','Para guardar recuerdos de nuestro encuentro.'),('🌙','Una caminata de la mano','Sin apuro, conversando y disfrutando el momento.'),('📞','Una llamada cuando me extrañes','Coordinamos un ratito para escucharnos.'),('💗','Un día para nosotros','Elegimos juntos qué hacer, sin importar si es algo sencillo.'),('🫂','Un abrazo después de un día difícil','Este vale lo puedes usar todas las veces que quieras.'),('🍦','Un heladito juntos','Tú eliges el sabor, yo te invito.')]

p=st.session_state.page
if p < 6:
    st.markdown('<div style="text-align:center;color:#b46c87;letter-spacing:9px;font-size:15px">'+''.join("♥" if i<=p else "♡" for i in range(6))+'</div>',unsafe_allow_html=True)
if p==0:
    hero('Tengo una cosita para ti','💌','Solo para ti')
    letter('Bueno, no soy muy creativo para estas cosas jajaja, pero quisiera hacer algo diferente para ti, ya que estamos a distancia. Me hubiera gustado darte algún detalle en persona, pero por ahora quisiera regalarte algo sencillo, humilde, pero bonito, hecho con mucho cariño.')
    next_button(1,'Abrir mi cartita ♡')
elif p==1:
    hero('Un poquito de mí y de ti','♡')
    letter('Quizás soy alguien un poco aburrido, pesadito a veces y tengo mis cosas también, pero me gustaría que sigamos conociéndonos y compartiendo más momentos.', 'Me gustas con tu forma de ser, con tu seriedad, tu carácter, tus cambios de humor y hasta cuando eres un poquito fría. No quisiera que cambies por mí, quiero seguir conociéndote así como eres.')
    next_button(2,'Todavía hay algo más… ♡')
elif p==2:
    hero('Aunque estemos lejitos','🌙')
    letter('Sé que la distancia puede generar inseguridades en ambos, pero quisiera que sigamos fortaleciendo lo nuestro, que tengamos confianza, que podamos hablar de las cosas que nos incomodan y, sobre todo, que no nos hagamos daño.', 'También quisiera que sepas que, si algún día necesitas de mi ayuda y está en mis manos ayudarte, puedes contar conmigo. No solamente quiero estar presente en tus momentos bonitos, sino también cuando las cosas no te estén yendo tan bien.')
    next_button(3,'Sigue leyendo ♡')
elif p==3:
    hero('Cuando nos veamos','🫶')
    letter('Tengo muchas ganas de que nos veamos, de salir contigo, ir a comer algo, darte algún regalito, abrazarte, darte muchos besitos y pasar tiempo juntos. Son cositas sencillas, pero que me gustaría vivir contigo.', 'No sé qué nos espera más adelante, pero sí sé que tengo ganas de seguir compartiendo cosas contigo y que ambos podamos poner de nuestra parte para tener una relación bonita.')
    next_button(4,'Hay algo que también quiero decirte…')
elif p==4:
    hero('Lo que me fue gustando de ti','♡')
    letter('También puedo reconocer que al principio tenía miedo y quizás todavía lo tenga un poquito, porque aún nos falta mucho por conocernos. Pero entre tantas conversaciones que hemos tenido, me fui enamorando de tu personalidad, de tu manera de hablarme y de lo sincera que eres. Me gusta que no seas hipócrita y que digas las cosas como las piensas.', 'Me gusta lo trabajadora que eres, aunque digas que solo quieres dormir jajaja. También me gusta que, cuando tienes que ser madura y tomar las cosas en serio, lo eres. Quizás tú no te des cuenta, pero fueron esas cositas de ti las que poco a poco me fueron cautivando.', 'Y bueno, todavía me quedan muchas cosas por conocer de ti, así como a ti de mí. Quisiera que nos demos esa oportunidad, que podamos disfrutar de lo bonito y también aprender a llevar aquellos momentos en los que no estemos de acuerdo.', 'No quisiera que por la distancia o por nuestras inseguridades dejemos de intentar algo que podría ser bonito para ambos.')
    next_button(5,'Ahora sí, una preguntita… ♡')
elif p==5:
    hero('Una preguntita para ti','💗')
    letter('Y bueno, quizás no sea la manera tradicional de preguntártelo, pero quería aprovechar lo poquito que sé hacer para darte este detalle.', 'Me hubiera gustado estar frente a ti, abrazarte y preguntártelo en persona, pero ya habrá oportunidad de darte ese abrazo que tengo tantas ganas de darte.', 'Quisiera preguntarte algo…')
    st.markdown('## ¿Te gustaría ser mi enamorada? ❤️')
    st.markdown(f'<div class="signature">Con cariño, {html.escape(DE)} ♡</div>',unsafe_allow_html=True)
    st.button('Sí, quiero ser tu enamorada 💗',type='primary',use_container_width=True,on_click=answer,args=('si',))
    st.button('Quiero hablarlo contigo primero',use_container_width=True,on_click=answer,args=('hablar',))
    st.button('Por ahora no',use_container_width=True,on_click=answer,args=('no',))
elif p>=6:
    a=st.session_state.answer
    messages={'si':'Sí, quiero ser tu enamorada ❤️','hablar':'Leí tu cartita 💌. Me gustaría que conversemos antes de decidir.','no':'Gracias por tu cartita y por lo que me dijiste. Por ahora prefiero no iniciar una relación.'}
    if a=='si':
        if p==6:
            hero('¡Ahora somos enamorados!','💞')
            if not st.session_state.surprise:
                st.balloons(); st.session_state.surprise=True
            letter('Bueno, ahora sí tienes enamorado jajaja. ❤️', 'Tengo unas cositas para regalarte, aunque por ahora no pueda dártelas en persona. Son unas tarjetitas que podrás guardar y utilizar cuando nos veamos.', 'Espero que podamos cumplir cada una de ellas y que poco a poco tengamos más momentos y recuerdos juntos. Te quiero mucho.')
            whatsapp('💌 Enviarle mi respuesta por WhatsApp',messages[a])
            st.caption('Se abrirá WhatsApp. Presiona Enviar para que Michael reciba tu respuesta.')
            next_button(7,'Abrir mis regalitos 🎁')
        else:
            hero('Tus vales de enamorada','🎁','Para nuestros próximos encuentros')
            letter('Estos vales son para ti. No tienen fecha de vencimiento ni son obligaciones. Cuando quieras usar uno, mándamelo por WhatsApp y lo coordinamos juntos.')
            for i,(emoji,title,desc) in enumerate(coupons):
                with st.expander(f'💌 Regalito {i+1:02d} · {title}'):
                    st.markdown(f'<div class="ticket"><small>VALE DE AMOR · {i+1:02d}</small><div class="emoji">{emoji}</div><h3>{html.escape(title)}</h3><p>{html.escape(desc)}</p></div>',unsafe_allow_html=True)
                    whatsapp('Canjear por WhatsApp',f'Amor, quiero canjear mi vale: {emoji} {title}. ¿Cuándo lo hacemos? ♡')
                    st.checkbox('Guardar en mis favoritos',key=f'fav{i}')
            fav=[f'{e} {t}' for i,(e,t,d) in enumerate(coupons) if st.session_state.get(f'fav{i}')]
            if fav: whatsapp('Enviar mis vales favoritos 💌','Mis vales favoritos para cuando nos veamos:\n'+'\n'.join(fav))
            st.download_button('Guardar todos mis vales en mi celular','VALES PARA NOSOTROS ♡\n\n'+'\n\n'.join(f'{e} {t}\n{d}' for e,t,d in coupons),file_name='mis_vales_de_amor.txt',mime='text/plain',use_container_width=True)
            wallet = '<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Mis regalitos</title><style>body{font-family:system-ui;background:#fff0f3;color:#793c55;max-width:650px;margin:auto;padding:20px}article{background:#fffaf8;border:2px dashed #dca0b3;border-radius:20px;padding:20px;margin:16px 0;text-align:center}a{display:block;background:#ad5274;color:white;padding:12px;border-radius:12px;text-decoration:none}h1{text-align:center}</style><h1>Mis regalitos ♡</h1><p>Para cuando nos veamos. Los coordinamos juntos.</p>'
            for i,(e,t,d) in enumerate(coupons):
                link = 'https://wa.me/'+PHONE+'?text='+quote(f'Amor, quiero canjear mi vale: {e} {t}. ¿Cuándo lo hacemos? ♡',safe='') if PHONE.isdigit() and 8<=len(PHONE)<=15 else ''
                wallet += f'<article><small>VALE {i+1:02d}</small><h2>{html.escape(e)} {html.escape(t)}</h2><p>{html.escape(d)}</p>' + (f'<a href="{html.escape(link,quote=True)}">Canjear por WhatsApp</a>' if link else '') + '</article>'
            wallet += '</html>'
            st.download_button('Guardar mis tarjetas bonitas (HTML) 💌',wallet,file_name='mis_regalitos.html',mime='text/html',use_container_width=True)
            with st.expander('Una cartita para cuando me extrañes'):
                letter('Si algún día me extrañas, escríbeme pues jajaja. Yo también tengo ganas de verte. Ya llegará el día en que podamos estar juntitos. Cuídate mucho, te quiero.')
            whatsapp('Mandarle mi respuesta de amor 💗',messages[a])
    else:
        hero('Gracias por leerme','♡')
        letter('Gracias por ser sincera conmigo. Respeto lo que sientes y tu decisión. No quiero que te sientas presionada; podemos hablar con tranquilidad cuando tú quieras.')
        if a in messages: whatsapp('Compartir mi respuesta por WhatsApp',messages[a])
        st.caption('Enviar tu respuesta es opcional.')
if p>0:
    st.button('← Volver',on_click=go,args=(p-1,),key='back')
st.caption('Hecho a mi manera, con un poquito de código y mucho cariño. ♡')
