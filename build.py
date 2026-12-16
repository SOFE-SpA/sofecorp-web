import re
s=open('orig.html').read()
APP='https://app.sofecorp.com'
def rep(a,b,count=1,must=True):
    global s
    n=s.count(a)
    if must and n==0: raise SystemExit('NO ENCONTRADO: '+a[:80])
    s=s.replace(a,b) if count==0 else s.replace(a,b,count)

# ── Head: fuentes, título, favicon, meta
rep('<meta name="viewport" content="width=device-width, initial-scale=1.0" />',
 '''<meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="description" content="SOFE: pagos, nómina, tesorería y cobranzas para la pequeña y mediana empresa en República Dominicana, en una sola plataforma conectada a tu banco." />
  <link rel="icon" type="image/png" href="/favicon.png" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500;600&display=swap" rel="stylesheet" />''')
s=re.sub(r'<title>[^<]*</title>','<title>SOFE — Soluciones Operacionales y Financieras para Empresas</title>',s)

# ── Paleta (logo original + azul petróleo)
s=re.sub(r':root \{.*?\n    \}', ''':root {
      --navy: #0F4C5C;        /* azul petróleo: títulos, fondos oscuros */
      --navy-light: #176375;
      --blue: #1B5FA8;        /* azul SOFE: enlaces, gráficos */
      --blue-light: #4A82C4;
      --blue-pale: #EEF4FB;
      --accent: #24803A;      /* verde avance: llamados a la acción */
      --accent-light: #E8F5EC;
      --accent-dark: #1F6E30;
      --orange: #B4500B;      /* naranja del logo (texto) */
      --sun: #F28C28;         /* naranja del logo (decoración) */
      --gray-50:  #f9fafc;
      --gray-100: #F4F6F9;
      --gray-200: #E6EAF0;
      --gray-300: #D5DBE3;
      --gray-400: #9AA6B5;
      --gray-600: #5B6575;
      --gray-800: #3A4556;
      --white: #ffffff;
      --text: #1B2430;
      --radius: 8px;
      --shadow-sm: 0 2px 10px rgba(15,76,92,0.07);
      --shadow: 0 4px 20px rgba(15,76,92,0.10);
      --shadow-lg: 0 8px 40px rgba(15,76,92,0.14);
    }''',s,count=1,flags=re.S)
s=s.replace("font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;","font-family: 'IBM Plex Sans', system-ui, -apple-system, 'Segoe UI', Arial, sans-serif;")
for a,b in [('rgba(197,160,40','rgba(36,128,58'),('rgba(12,30,53','rgba(15,76,92'),('rgba(3,105,161','rgba(27,95,168'),
            ('rgba(37,99,200','rgba(27,95,168'),('rgba(232,118,26','rgba(242,140,40'),('#C5A028','#24803A'),('#1a3a72','#176375')]:
    s=s.replace(a,b)
s=s.replace('background: linear-gradient(160deg, #f0f5ff 0%, #e8f4fb 40%, #f4faf7 100%);','background: linear-gradient(160deg, #F4F6F9 0%, #EAF3F5 45%, #F1F8F3 100%);')
# estilos del logo
s=s.replace('.nav-logo-icon { display: flex; align-items: center; }','.nav-logo img { height: 40px; width: auto; display: block; }\n    .footer-logo-wrap img { height: 44px; width: auto; display: block; }\n    .hp { position: absolute; left: -9999px; width: 1px; height: 1px; overflow: hidden; }\n    .form-error { display: none; margin-top: 10px; font-size: 13px; color: #9B1C1C; }')

# ── Logo en nav y footer
s=re.sub(r'<a href="#" class="nav-logo">.*?</a>','<a href="#inicio" class="nav-logo" aria-label="SOFE, inicio"><img src="/sofe-logo.png" alt="SOFE" /></a>',s,count=1,flags=re.S)
s=re.sub(r'<div class="footer-logo-wrap">.*?</div>\n      </div>','<div class="footer-logo-wrap"><img src="/sofe-logo-negativo.png" alt="SOFE" /></div>',s,count=1,flags=re.S)

# ── Navegación: sin acceso interno en el menú público
s=re.sub(r'\n    <a href="https://sofecorp-portal.onrender.com/login\?portal=sofe" target="_blank" class="nav-cta".*?</a>','',s,count=1,flags=re.S)
s=re.sub(r'\n    <a href="https://sofecorp-portal.onrender.com/login\?portal=sofe" target="_blank" class="mm-btn"[^\n]*','',s,count=1)
s=s.replace('https://sofecorp-portal.onrender.com/login?portal=cliente',APP+'/login?portal=cliente')
s=s.replace('href="https://sofecorp-portal.onrender.com/login?portal=sofe" target="_blank">Administración SOFE (Interno)','href="https://admin.sofecorp.com/login" target="_blank" rel="noopener">Acceso equipo SOFE')
s=s.replace('target="_blank" class','target="_blank" rel="noopener" class')
rep('Acceder — Portal Cliente PyME','Acceso empresas')
rep('Acceso Empresas (Portal Cliente)','Acceso empresas')

# ── Hero
rep('<h1>Orquesta todos tus pagos empresariales desde <em>un solo lugar</em></h1>','<h1>Pagos, nómina y tesorería de tu empresa desde <em>un solo lugar</em></h1>')
rep('Nómina, proveedores, tesorería y conciliación — en una sola plataforma, integrada con tu banco, con control total.','Paga a proveedores y nómina, controla aprobaciones, mira tu caja de todos los bancos y concilia, en una sola plataforma conectada a tu banco.')
for a,b in [('Banco Popular</span>','Banco principal</span>'),('BHD León</span>','Banco 2</span>'),('Banreservas</span>','Banco 3</span>')]: rep(a,b)
rep('<span class="dash-live">En vivo</span>','<span class="dash-live">Ejemplo</span>')
s=re.sub(r'<div class="trust-bar">.*?</div>\n</div>','''<div class="trust-bar">
  <div class="trust-bar-inner">
    <span class="trust-label">Multibanco desde el primer día</span>
    <div class="trust-banks">
      <span class="trust-bank">Saldos de todos tus bancos</span>
      <span class="trust-bank">Pagos ACH y LBTR</span>
      <span class="trust-bank">Nómina TSS</span>
      <span class="trust-bank">Doble aprobación</span>
      <span class="trust-bank">Sin custodia de fondos</span>
    </div>
  </div>
</div>''',s,count=1,flags=re.S)

# ── Textos generales
rep('Cada semana, miles de empresas en la región pierden horas en procesos que deberían ser automáticos.','Cada semana, muchas empresas pierden horas en procesos que podrían ser automáticos.')
rep('La fintech de pagos B2B para la empresa latinoamericana','Tecnología financiera para la empresa dominicana')
rep('Somos SOFECorp, una plataforma middleware de servicios financieros construida para la empresa mediana de República Dominicana. Facilitamos pagos, tesorería y cobranzas entre empresas y bancos, sin intermediar fondos.',
    'SOFE es una plataforma de servicios financieros para la pequeña y mediana empresa formal de República Dominicana. Ordenamos pagos, nómina, tesorería y cobranzas entre tu empresa y tus bancos, sin intermediar fondos.')
rep('Democratizar el acceso a infraestructura financiera de clase mundial para la empresa mediana. Que las capacidades que hoy solo tienen las grandes corporaciones estén al alcance de cualquier empresa bien gestionada.',
    'Poner al alcance de la pequeña y mediana empresa las herramientas financieras que hoy solo tienen las grandes corporaciones.')
rep('Somos un intermediario de iniciación de pagos (PISP). Nunca custodiamos fondos: orquestamos instrucciones entre tu empresa y tus bancos, garantizando trazabilidad, control y cumplimiento en cada operación.',
    'Somos un proveedor de tecnología. Nunca custodiamos fondos: preparamos, aprobamos y enviamos instrucciones a tu banco, con trazabilidad y control en cada operación. El banco ejecuta y custodia.')
rep('Equipo local en Santo Domingo, República Dominicana. Construidos para el mercado dominicano con visión regional. Hablamos tu idioma, conocemos tu banco y entendemos tu regulación.',
    'Construida para el mercado dominicano, con visión regional en el Caribe. Hablamos tu idioma y conocemos tu operación: TSS, DGII, ACH y LBTR.')
rep('Regulación BCRD','Normativa dominicana')
rep('Equipo local RD','Hecho para RD')
rep('Carga desde ERP (SAP, Oracle, CSV)','Carga desde tu ERP o archivo (CSV, Excel)')
rep('Saldos consolidados multi-banco en tiempo real','Saldos consolidados de todos tus bancos')
rep('Conciliación bancaria automática con vista de cartola','Conciliación bancaria automática con el estado de cuenta')
rep('Links de cobro electrónico por email','Solicitudes de cobro por correo electrónico')
rep('SOFECorp se posiciona entre tu empresa y tus bancos, orquestando cada instrucción de forma segura y trazable.','SOFE se ubica entre tu empresa y tus bancos y ordena cada instrucción de forma segura y trazable.')
rep('Validamos, registramos en ledger inmutable y enrutamos la instrucción al banco correcto. Sin tocar los fondos.','Validamos, registramos cada paso y enviamos la instrucción al banco correcto. Sin tocar los fondos.')
rep('Tu banco partner procesa el pago bajo su licencia. Te notificamos la confirmación en tiempo real vía webhook.','Tu banco procesa el pago bajo su licencia. Te avisamos cuando lo confirma, en el portal, por correo o a tu sistema.')
rep('SOFECorp está diseñado para empresas medianas dominicanas que han crecido más rápido que sus procesos financieros.','SOFE está pensado para empresas dominicanas que crecieron más rápido que sus procesos financieros.')
rep('Sin implementaciones interminables. Sin licencias ocultas. Elige los módulos que necesitas y activa SOFECorp con tu banco actual.','Sin implementaciones interminables. Elige los módulos que necesitas y empieza con tu banco actual.')
# precios: sin montos publicados hasta definir el modelo
s=re.sub(r'<span class="plan-price"[^>]*>Desde RD\$ [0-9,]+/mes</span>','<span class="plan-price">Según volumen</span>',s)
rep('El combo más solicitado. Pagos completos','Pagos completos')
rep('* Precios referenciales. Cotización final según volumen de transacciones y bancos conectados. Todos los planes incluyen soporte en español y onboarding guiado.','El precio depende del volumen de operaciones y de los bancos conectados. Todos los planes incluyen soporte en español e incorporación guiada.')
rep('Cuéntanos tu caso y te enviamos una propuesta en 24 horas.','Cuéntanos tu caso y te enviamos una propuesta.')
rep('SOFECorp no compite con tu banco — te ayuda a llegar a más empresas con una propuesta que hoy no tienes.','SOFE no compite con tu banco: te ayuda a llegar a más empresas con una propuesta que hoy no tienes.')
rep('SOFECorp construye y mantiene la plataforma. Tú aportas la licencia. Revenue share acordado.','SOFE construye y mantiene la plataforma. Tú aportas la licencia y la ejecución bancaria.')
rep('Revenue share por cada transacción orquestada','Modelo comercial acordado con cada banco')
rep('Lo que SOFECorp aporta al banco partner','Lo que SOFE aporta al banco aliado')
rep('Clientes nuevos que llegan referidos por SOFECorp','Clientes nuevos que llegan referidos por SOFE')
rep('Hablar con el equipo SOFECorp →','Hablar con el equipo SOFE →')
rep('SOFECorp opera bajo los estándares de seguridad y cumplimiento que exige el sector bancario dominicano.','La seguridad está en el diseño de SOFE desde el primer día.')
# tarjetas de seguridad: solo lo construido
s=re.sub(r'<h3>Arquitectura PCI-DSS</h3>\s*<p>.*?</p>','<h3>Doble factor de acceso</h3>\n        <p>Ingreso con código por correo o app autenticadora, control de sesiones y dispositivos, y bloqueo ante intentos fallidos.</p>',s,flags=re.S)
s=re.sub(r'<h3>Ley 155-17</h3>\s*<p>.*?</p>','<h3>Ley 155-17</h3>\n        <p>Verificación de cada empresa (KYB) al incorporarla, alineada con la normativa de prevención de lavado de activos.</p>',s,flags=re.S)
s=re.sub(r'<h3>Sin tocar fondos</h3>\s*<p>.*?</p>','<h3>Sin tocar fondos</h3>\n        <p>SOFE prepara y envía instrucciones. El banco ejecuta y custodia. Nunca somos contraparte.</p>',s,flags=re.S)
s=re.sub(r'<h3>Ledger inmutable</h3>\s*<p>.*?</p>','<h3>Auditoría completa</h3>\n        <p>Cada operación queda registrada: quién la preparó, quién la aprobó y cuándo se ejecutó.</p>',s,flags=re.S)
s=re.sub(r'<h3>OAuth2 · mTLS · FAPI</h3>\s*<p>.*?</p>','<h3>Integraciones seguras</h3>\n        <p>Llaves API con permisos por función, direcciones IP permitidas y avisos firmados a tus sistemas.</p>',s,flags=re.S)
s=re.sub(r'<h3>AWS · Alta disponibilidad</h3>\s*<p>.*?</p>','<h3>Datos cifrados</h3>\n        <p>Información cifrada en tránsito y en reposo, en infraestructura de nube con respaldos diarios.</p>',s,flags=re.S)
rep('Una sesión de 30 minutos. Sin compromiso. Te mostramos cómo SOFECorp resuelve los procesos financieros de tu empresa.','Una sesión de 30 minutos, sin compromiso. Te mostramos cómo SOFE ordena los procesos financieros de tu empresa.')
rep('Ve SOFECorp en acción','Ve SOFE en acción')
rep('Implementación guiada, orientada a tiempo reducido','Incorporación guiada, en pocos días')
rep('Modelo PISP: operas con tu banco actual','Operas con tu banco actual')
rep('Soporte en español, equipo local en RD','Soporte en español')
rep('Precios transparentes desde RD$ 1,500/mes','Precio según el volumen de tu empresa')
rep('Equipo local','Hecho para RD',must=False)
# FAQ
rep('¿Necesito cambiar de banco para usar SOFECorp?','¿Necesito cambiar de banco para usar SOFE?')
rep('No. SOFECorp opera con tu banco actual. Somos un middleware que se conecta a los bancos con los que ya trabajas: Banco Popular, BHD León, Banreservas y otros. No tienes que abrir cuentas nuevas.','No. SOFE trabaja con los bancos que ya usas: consulta los saldos de todos y prepara los pagos para que tu banco los ejecute. No tienes que abrir cuentas nuevas.')
rep('El onboarding típico toma entre 5 y 10 días hábiles: configuración de la empresa, conexión con tu banco y capacitación del equipo. Contamos con soporte dedicado durante todo el proceso.','La incorporación incluye la configuración de la empresa, la conexión con tus bancos y la capacitación del equipo. Te acompañamos durante todo el proceso.')
rep('¿SOFECorp maneja o custodia mis fondos?','¿SOFE maneja o custodia mis fondos?')
rep('No. Somos un intermediario de iniciación de pagos (PISP). Nunca tocamos tus fondos: tu banco ejecuta y custodia en todo momento. SOFECorp solo orquesta las instrucciones.','No. Nunca tocamos tus fondos: tu banco ejecuta y custodia en todo momento. SOFE solo prepara y envía las instrucciones.')
rep('SOFECorp está diseñado conforme a estándares PCI-DSS, opera bajo AWS con alta disponibilidad y registra cada operación en un ledger inmutable. Cumplimos con la Ley 155-17 de prevención de lavado de activos en el proceso de onboarding de clientes.','Usa doble factor de acceso, cifra los datos y registra cada operación con su responsable. Al incorporar cada empresa verificamos su identidad, en línea con la Ley 155-17.')
rep('¿Puedo integrar SOFECorp con mi ERP?','¿Puedo integrar SOFE con mi ERP?')
rep('Sí. Soportamos carga de archivos desde SAP, Oracle/NetSuite, QuickBooks y archivos CSV/Excel. También ofrecemos API REST para integraciones directas con cualquier sistema.','Sí. Puedes cargar archivos CSV o Excel exportados de tu sistema y también conectar tu ERP directamente por API, con llaves de acceso y permisos por función.')
rep('Empezamos con contratos mensuales sin permanencia mínima. Los planes anuales incluyen un descuento del 15%. Conversamos de eso en la demo.','Lo conversamos en la demo según el tamaño y las necesidades de tu empresa.')
# Footer
rep('Soluciones Operativas y Financieras para Empresas. República Dominicana','Soluciones Operacionales y Financieras para Empresas. República Dominicana')
s=s.replace('<a href="mailto:hola@sofecorp.com.do">hola@sofecorp.com.do</a>','<a href="mailto:admin@sofecorp.com">admin@sofecorp.com</a>')
s=s.replace('\n      <a href="https://sofecorp.com.do" target="_blank">sofecorp.com.do</a>','')
s=s.replace('<a href="#">Santo Domingo, RD</a>','<span style="color:rgba(255,255,255,0.55);font-size:14px">Santo Domingo, RD</span>')
rep('© 2026 SOFECorp · Soluciones Operativas y Financieras para Empresas','© 2026 Soluciones Operacionales y Financieras para Empresas SpA')
s=s.replace('Soluciones Operativas','Soluciones Operacionales')
# resto de "SOFECorp" en textos visibles
s=re.sub(r'SOFECorp(?![\w.-]*\.(com|onrender))','SOFE',s)

# ── Formularios reales
def form_fix(fid, kind):
    global s
    i=s.index(f'<form id="{fid}"'); j=s.index('</form>',i)+7
    f=s[i:j]
    f=f.replace(f'onsubmit="submit{"Demo" if kind=="demo" else "Cotizacion"}(event)"','onsubmit="submitLead(event, \''+kind+'\')" novalidate="false"')
    f=f.replace('placeholder="Tu nombre"','name="name" autocomplete="name" placeholder="Tu nombre"')
    f=f.replace('placeholder="Nombre de la empresa"','name="company" autocomplete="organization" placeholder="Nombre de la empresa"')
    f=f.replace('type="email" placeholder','type="email" name="email" autocomplete="email" placeholder')
    f=f.replace('type="tel" placeholder','type="tel" name="phone" autocomplete="tel" placeholder')
    f=f.replace('placeholder="CFO, Gerente Financiero, Director..."','name="jobTitle" placeholder="CFO, Gerente Financiero, Director..."')
    f=f.replace('<textarea rows="3"','<textarea name="message" rows="3" maxlength="2000"')
    for val,txt in [('pagos','💳 Pagos'),('tesoreria','🏦 Tesorería'),('cobranzas','📥 Cobranzas')]:
        f=re.sub(r'<input type="checkbox"( checked)? /> '+re.escape(txt), lambda m:f'<input type="checkbox" name="modules" value="{val}"{m.group(1) or ""} /> {txt}', f)
        f=f.replace(f'<option>{txt}',f'<option value="{val}">{txt}')
    f=f.replace('<option>Suite completa','<option value="suite">Suite completa')
    if kind=='demo': f=f.replace('<select>','<select name="modules">',1)
    else: f=f.replace('<select>','<select name="volume">',1)
    f=f.replace('<button type="submit"','<div class="hp" aria-hidden="true"><label>Sitio web <input type="text" name="website" tabindex="-1" autocomplete="off" /></label></div>\n          <button type="submit"')
    f=f.replace('</form>','  <p class="form-error" role="alert">No pudimos enviar tu solicitud. Intenta de nuevo o escríbenos a <a href="mailto:admin@sofecorp.com">admin@sofecorp.com</a>.</p>\n        </form>')
    s=s[:i]+f+s[j:]
form_fix('cotizacionForm','cotizacion'); form_fix('demoForm','demo')
rep('Respondemos en menos de 24 horas hábiles · Sin compromiso','Te respondemos en 1 día hábil · Sin compromiso',count=0)
s=s.replace('Recibirás nuestra propuesta en las próximas 24 horas.','Te enviaremos una propuesta a la brevedad.')
s=s.replace('Nos pondremos en contacto contigo en las próximas 24 horas.','Te contactaremos en 1 día hábil para agendar la demo.')
rep('Completa el formulario y te contactamos en menos de 24 horas.','Completa el formulario y te contactamos para agendarla.')

# Script: envío real
new_js='''  // Formularios: envían la solicitud a la API de SOFE
  const API_URL = 'https://api.sofecorp.com';
  async function submitLead(e, kind) {
    e.preventDefault();
    const form = e.target;
    if (!form.reportValidity()) return;
    const btn = form.querySelector('button[type=submit]');
    const err = form.querySelector('.form-error');
    const fd = new FormData(form);
    const body = { kind, modules: fd.getAll('modules').filter(Boolean) };
    ['name','company','email','phone','jobTitle','volume','message','website'].forEach(k => {
      const v = fd.get(k); if (v) body[k] = String(v);
    });
    btn.disabled = true; err.style.display = 'none';
    try {
      const r = await fetch(API_URL + '/api/v1/public/leads', {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body)
      });
      if (!r.ok) throw new Error(String(r.status));
      form.style.display = 'none';
      document.getElementById(kind === 'demo' ? 'successMsg' : 'cotizacionMsg').style.display = 'block';
    } catch (_) {
      err.style.display = 'block';
    } finally {
      btn.disabled = false;
    }
  }
'''
s=re.sub(r'  // Demo form\n.*?// Nav shadow on scroll','  '+new_js.strip()+'\n\n  // Nav shadow on scroll',s,count=1,flags=re.S)
s=s.replace('novalidate="false"','')
open('index.html','w').write(s)
import collections
left=[w for w in ['onrender','sofecorp.com.do','PISP','PCI','AWS','Banco Popular','BHD','Banreservas','Scotiabank','RD$ 1,500','SOFECorp','Operativas','#0C1E35'] if w in s]
print('RESTOS:',left)
s=open('index.html').read()
s=s.replace('.form-check input { accent-color:var(--accent); width:16px; height:16px; }','.form-check input { accent-color:var(--accent); width:16px; height:16px; }\n    .form-group .form-check { display:flex; margin:0; font-weight:500; }\n    .form-group .form-check input { width:16px; height:16px; padding:0; flex:none; }')
s=s.replace('(links de cobro, cartera)','(solicitudes de cobro, cartera)')
open('index.html','w').write(s)
s=open('index.html').read()
s=s.replace('.seguridad-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; }','.seguridad-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }\n    @media (max-width: 860px) { .seguridad-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }\n    @media (max-width: 560px) { .seguridad-grid { grid-template-columns: 1fr; } }\n    @media (max-width: 640px) { nav .nav-cta { display: none !important; } }')
open('index.html','w').write(s)

# ── 16-dic-2026: SOFE empresa chilena, base Chile y operación en República Dominicana ──
s=open('index.html').read()
def r2(a,b,count=0):
    global s
    if a not in s: raise SystemExit('NO ENCONTRADO: '+a[:90])
    s=s.replace(a,b) if count==0 else s.replace(a,b,count)
r2('pequeña y mediana empresa en República Dominicana, en una sola plataforma','pequeña y mediana empresa en Chile y República Dominicana, en una sola plataforma')
r2('<div class="hero-badge">República Dominicana</div>','<div class="hero-badge">Chile · República Dominicana</div>')
# Panel de ejemplo en pesos chilenos
for a,b in [('RD$ 4.2M','$ 425 M'),('RD$ 1.1M','$ 112 M'),('RD$ 890K','$ 89 M'),('RD$ 320K','$ 32 M'),
            ('RD$ 2,450,000','$ 245.000.000'),('RD$ 1,180,000','$ 118.000.000'),('RD$ 610,000','$ 61.000.000'),('RD$ 4,240,000','$ 424.000.000')]:
    r2(a,b)
r2('<span class="trust-bank">Pagos ACH y LBTR</span>','<span class="trust-bank">Transferencias TEF, ACH y LBTR</span>')
r2('<span class="trust-bank">Nómina TSS</span>','<span class="trust-bank">Nómina con Previred y TSS</span>')
r2('<p>Cálculos manuales de TSS, AFP y SFS. Errores frecuentes, tiempo perdido, riesgo de incumplimiento fiscal y laboral.</p>',
   '<p>Cálculo manual de cotizaciones e impuestos: AFP, salud y cesantía en Chile; TSS en República Dominicana. Errores frecuentes, tiempo perdido y riesgo de incumplimiento laboral y tributario.</p>')
r2('<h2>Tecnología financiera para la empresa dominicana</h2>','<h2>Tecnología financiera para la pequeña y mediana empresa</h2>')
r2('SOFE es una plataforma de servicios financieros para la pequeña y mediana empresa formal de República Dominicana. Ordenamos pagos, nómina, tesorería y cobranzas entre tu empresa y tus bancos, sin intermediar fondos.',
   'SOFE es una empresa chilena de tecnología financiera para la pequeña y mediana empresa. Opera en Chile y en República Dominicana, y ordena pagos, nómina, tesorería y cobranzas entre tu empresa y tus bancos, sin intermediar fondos.')
r2('<p>Construida para el mercado dominicano, con visión regional en el Caribe. Hablamos tu idioma y conocemos tu operación: TSS, DGII, ACH y LBTR.</p>',
   '<p>Con base en Santiago de Chile y operación en República Dominicana. Cada empresa trabaja con las reglas de su país: SII, Previred, TEF y CLP en Chile; DGII, TSS, ACH y LBTR en República Dominicana.</p>')
r2('<span class="quienes-val">Hecho para RD</span>','<span class="quienes-val">Chile y República Dominicana</span>')
r2('<span class="quienes-val">Normativa dominicana</span>','<span class="quienes-val">Normativa de cada país</span>')
# Servicios
r2('Pagos, Tesorería y Cobranzas integrados en una plataforma unificada, conectada a tus bancos y adaptada a los procesos de tu empresa.',
   'Pagos, Tesorería y Cobranzas integrados en una plataforma unificada, conectada a tus bancos y adaptada a los procesos de tu empresa. Un solo ingreso para todas las empresas de tu grupo y app móvil (en pruebas).')
r2('<li>Nómina como lote bancario ACH</li>','<li>Nómina con cálculo según el país y archivo Previred en Chile</li>')
r2('<li>Aprobaciones con doble control (Maker/Checker)</li>','<li>Firmas por monto y nivel de aprobador, con doble control (Maker/Checker)</li>\n          <li>Retenciones: honorarios en Chile; ITBIS e ISR en República Dominicana</li>\n          <li>Cuentas por pagar con orden de compra y documentos SII o NCF</li>')
r2('<li>Directorio de beneficiarios verificados (RNC/DGII)</li>','<li>Directorio de beneficiarios verificados (RUT o RNC)</li>')
r2('<li>Alertas de liquidez configurables</li>','<li>Alertas de liquidez configurables</li>\n          <li>Créditos bancarios y posición financiera</li>\n          <li>Feriados bancarios de cada país</li>')
r2('<li>Directorio de clientes/deudores con historial</li>','<li>Directorio de clientes/deudores con historial</li>\n          <li>Facturas con documento SII o NCF</li>')
r2('<li>Alertas preventivas de vencimiento (3 días antes)</li>','<li>Recordatorios automáticos antes del vencimiento</li>')
r2('SOFE está pensado para empresas dominicanas que crecieron más rápido que sus procesos financieros.','SOFE está pensado para empresas que crecieron más rápido que sus procesos financieros.')
# Seguridad
r2('<h3>Ley 155-17</h3>\n        <p>Verificación de cada empresa (KYB) al incorporarla, alineada con la normativa de prevención de lavado de activos.</p>',
   '<h3>Prevención de lavado de activos</h3>\n        <p>Verificación de cada empresa (KYB) al incorporarla, según la normativa de cada país: Ley 19.913 en Chile y Ley 155-17 en República Dominicana.</p>')
r2('Al incorporar cada empresa verificamos su identidad, en línea con la Ley 155-17.','Al incorporar cada empresa verificamos su identidad, según la normativa de prevención de lavado de activos de cada país (Ley 19.913 en Chile y Ley 155-17 en República Dominicana).')
r2('<div class="stat-value">RD</div>\n            <div class="stat-label">Hecho para RD</div>','<div class="stat-value">CL · RD</div>\n            <div class="stat-label">Chile y Rep. Dominicana</div>')
# Formularios: país y teléfono
r2('placeholder="+1 (809)"','placeholder="+56 9 · +1 809"')
r2('''          <div class="form-group">
            <label>Módulos de interés</label>''','''          <div class="form-group">
            <label>País de la empresa *</label>
            <select name="country" required>
              <option value="">Seleccionar...</option>
              <option value="CL">Chile</option>
              <option value="DO">República Dominicana</option>
            </select>
          </div>
          <div class="form-group">
            <label>Módulos de interés</label>''',1)
r2('''            <input type="text" name="jobTitle" placeholder="CFO, Gerente Financiero, Director..." required />
          </div>''','''            <input type="text" name="jobTitle" placeholder="CFO, Gerente Financiero, Director..." required />
          </div>
          <div class="form-group">
            <label>País de la empresa *</label>
            <select name="country" required>
              <option value="">Seleccionar...</option>
              <option value="CL">Chile</option>
              <option value="DO">República Dominicana</option>
            </select>
          </div>''',1)
r2("['name','company','email','phone','jobTitle','volume','message','website']","['name','company','email','phone','jobTitle','country','volume','message','website']")
# Pie de página
r2('<p class="footer-tagline">Soluciones Operacionales y Financieras para Empresas. República Dominicana</p>','<p class="footer-tagline">Soluciones Operacionales y Financieras para Empresas. Chile · República Dominicana</p>')
r2('<span style="color:rgba(255,255,255,0.55);font-size:14px">Santo Domingo, RD</span>','<span style="color:rgba(255,255,255,0.55);font-size:14px">Santiago, Chile</span>')
r2('<span>© 2026 Soluciones Operacionales y Financieras para Empresas SpA</span>\n    <span>Santo Domingo, República Dominicana</span>',
   '<span>© 2026 Soluciones Operacionales y Financieras para Empresas SpA · RUT 78.574.433-0</span>\n    <span>Santiago, Chile · Operación en República Dominicana</span>')
open('index.html','w').write(s)
print('RD$ restantes:', s.count('RD$'), '· Santo Domingo:', s.count('Santo Domingo'))
