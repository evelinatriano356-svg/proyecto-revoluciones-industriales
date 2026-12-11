import streamlit as st

st.set_page_config(page_title="Las cuatro revoluciones industriales", page_icon="🏭", layout="wide")

st.markdown("""
<style>
.main {background:#f7f9fc}
.block-container {padding-top:2rem}
.hero {padding:2rem;border-radius:16px;background:linear-gradient(120deg,#183b56,#2c698d);color:white}
.hero h1,.hero p {color:white}
</style>
""", unsafe_allow_html=True)

data = [
{"title":"1.ª Revolución: vapor y carbón","period":"1760–1870","symbol":"Máquina de vapor","year":"1769 (mejoras de James Watt)","energy":"Carbón y vapor de agua","materials":"Hierro, carbón, algodón y madera","summary":"La mecanización transformó los talleres en fábricas y aumentó el uso de máquinas.","axes":[("Atmósfera","Humo, hollín y SO₂; primeras emisiones masivas de CO₂."),("Hidrósfera","Ríos teñidos por tintes textiles y agua consumida por las calderas."),("Litósfera","Minería de carbón y hierro; escombreras y erosión por tala."),("Biósfera","Pérdida de hábitat por tala masiva y expansión urbana."),("Cadena trófica","Al talar bosques se destruye el eslabón de productores; la caza y la pesca pasan a escala comercial.")],"balance":"La producción mecanizada permitió fabricar más productos, pero aumentó la extracción de carbón, la contaminación y la transformación de los ecosistemas."},
{"title":"2.ª Revolución: petróleo, electricidad y acero","period":"1870–1914","symbol":"Bombilla eléctrica","year":"1879 (lámpara incandescente práctica de Edison)","energy":"Electricidad, petróleo y carbón","materials":"Acero, cobre, petróleo, vidrio y caucho","summary":"La electricidad, los motores y el acero impulsaron las fábricas, el transporte y las comunicaciones.","axes":[("Atmósfera","Smog fotoquímico; SO₂ y NOx que generan lluvia ácida; plomo de la gasolina."),("Hidrósfera","Derrames de petróleo, aguas negras sin tratar y mercurio industrial."),("Litósfera","Minería de carbón, hierro y cobre; suelos con metales pesados."),("Biósfera","Bosques dañados por lluvia ácida y ríos sin peces."),("Cadena trófica","La lluvia ácida afecta la vegetación acuática y puede debilitar la base de la cadena; también crece la sobrepesca.")],"balance":"La electrificación y la producción en masa mejoraron la vida cotidiana, aunque los combustibles fósiles y los residuos industriales generaron nuevos impactos."},
{"title":"3.ª Revolución: nuclear, electrónica e internet","period":"1945–2000","symbol":"Transistor y computadora","year":"1947 (invención del transistor)","energy":"Electricidad y energía nuclear, además de petróleo y gas","materials":"Silicio, cobre, aluminio, plásticos y materiales radiactivos","summary":"La electrónica, la automatización y las tecnologías de información cambiaron la industria y la comunicación.","axes":[("Atmósfera","CFC que dañan la capa de ozono y aumento de emisiones de CO₂."),("Hidrósfera","Microplásticos, contaminación térmica y radiactividad tras accidentes como Chernóbil (1986)."),("Litósfera","Residuos radiactivos de vida larga y residuos electrónicos."),("Biósfera","Extinción acelerada; el DDT adelgaza las cáscaras de huevo; zonas muertas por fertilizantes."),("Cadena trófica","Bioacumulación y biomagnificación: algunas sustancias tóxicas se concentran al subir de nivel; eutrofización y sobrepesca industrial.")],"balance":"La informática y la automatización facilitaron el acceso a la información, pero también aumentaron los residuos electrónicos y ciertos contaminantes."},
{"title":"4.ª Revolución: Industria 4.0","period":"2001–actualidad","symbol":"Inteligencia artificial, sensores e Internet de las cosas","year":"Década de 2010 (expansión del concepto Industria 4.0)","energy":"Electricidad; puede provenir de fuentes renovables o no renovables","materials":"Litio, cobalto, tierras raras, silicio, cobre y plásticos","summary":"Integra inteligencia artificial, robótica, sensores, datos y conexión digital en los procesos productivos.","axes":[("Atmósfera","Electricidad consumida por centros de datos y emisiones asociadas a la fabricación y al reciclaje informal."),("Hidrósfera","Agua para enfriar centros de datos y evaporación de salares relacionada con la extracción de litio."),("Litósfera","Minería de litio, cobalto y tierras raras; residuos electrónicos y rellenos."),("Biósfera","Riesgo de pérdida de hábitat y polinizadores; también se usa monitoreo satelital e inteligencia artificial para apoyar la conservación."),("Cadena trófica","Los microplásticos pueden llegar a distintos niveles de la cadena; la pérdida de polinizadores afecta a los productores.")],"balance":"La conectividad y la inteligencia artificial pueden mejorar la eficiencia y el monitoreo ambiental, pero requieren energía, minerales y una gestión responsable de residuos."}
]

st.markdown('<div class="hero"><h1>🏭 Las cuatro revoluciones industriales</h1><p>Inventos, energía, materiales e impactos en los cinco ejes ambientales.</p></div>', unsafe_allow_html=True)
st.sidebar.title("📚 Menú del proyecto")
st.sidebar.write("Selecciona una de las siete secciones.")
section = st.sidebar.radio("Ir a:",["Inicio","Línea de tiempo","1.ª Revolución","2.ª Revolución","3.ª Revolución","4.ª Revolución","Propuesta de valor"])

if section == "Inicio":
    st.header("Bienvenida")
    st.write("Esta aplicación explica cómo las cuatro revoluciones industriales transformaron la producción, la tecnología y la relación de las personas con el planeta Tierra.")
    c1,c2,c3=st.columns(3)
    c1.metric("Etapas","4 revoluciones")
    c2.metric("Ejes ambientales","5")
    c3.metric("Secciones","7")
    st.subheader("¿Para qué sirve?")
    st.write("Para conocer los principales inventos, fuentes de energía, materiales e impactos ambientales de cada etapa industrial.")
    st.subheader("¿Cómo se usa?")
    st.write("Abre el menú de la izquierda y selecciona una sección. Lee las fichas y compara los cinco ejes ambientales.")
    st.info("Pregunta guía: ¿Cómo podemos aprovechar la tecnología sin dañar los ecosistemas?")
elif section == "Línea de tiempo":
    st.header("🕰️ Línea de tiempo")
    st.caption("Las fechas son periodos de referencia; los cambios industriales ocurrieron gradualmente.")
    for i,r in enumerate(data,1):
        st.subheader(f"{i}. {r['title']}")
        st.write(f"**Periodo:** {r['period']}  |  **Invento símbolo:** {r['symbol']}")
        st.divider()
elif section in ["1.ª Revolución","2.ª Revolución","3.ª Revolución","4.ª Revolución"]:
    r=data[["1.ª Revolución","2.ª Revolución","3.ª Revolución","4.ª Revolución"].index(section)]
    st.header(r["title"])
    st.subheader(f"Periodo: {r['period']}")
    st.write(r["summary"])
    left,right=st.columns(2)
    with left:
        st.markdown("#### ⚙️ Ficha tecnológica")
        st.write(f"**Invento símbolo:** {r['symbol']}")
        st.write(f"**Año:** {r['year']}")
    with right:
        st.markdown("#### 🔋 Recursos")
        st.write(f"**Energía:** {r['energy']}")
        st.write(f"**Materiales:** {r['materials']}")
    st.subheader("Los cinco ejes ambientales")
    for name,desc in r["axes"]:
        with st.expander(name,expanded=True):
            st.write(desc)
    st.subheader("Balance")
    st.write(r["balance"])
else:
    st.header("🌎 Propuesta de valor: tecnología y cuidado del planeta")
    st.subheader("Reflexión")
    st.write("La actividad humana ha transformado el planeta. Las revoluciones industriales han permitido crear máquinas, transportes, medicinas y medios de comunicación, pero también han aumentado la extracción de recursos, las emisiones y los residuos. Como sociedad, podemos disminuir el impacto negativo si usamos la tecnología con responsabilidad, ahorramos energía y protegemos los ecosistemas. El cambio depende de decisiones individuales, comunitarias, empresariales y de gobierno.")
    st.subheader("Tres acciones concretas y comprobables")
    st.markdown("""
    1. **Ahorrar electricidad:** apagar luces y desconectar cargadores cuando no se utilicen; comprobar el ahorro comparando el consumo mensual.
    2. **Separar residuos electrónicos:** llevar pilas, cables y aparatos en desuso a un centro de acopio autorizado y conservar el comprobante.
    3. **Cuidar el agua:** reparar fugas y reutilizar agua cuando sea seguro; revisar semanalmente que no haya desperdicio en casa o escuela.
    """)
    st.subheader("Tecnologías y decisiones que ya funcionan")
    st.write("Los focos LED, paneles solares, transporte público eficiente, tratamiento de aguas residuales, reciclaje formal y monitoreo satelital ayudan a reducir impactos cuando se aplican y mantienen correctamente.")
    st.subheader("El nosotros")
    st.write("Nosotros podemos participar desde la casa, la escuela y la comunidad. Si trabajamos en equipo, medimos nuestros avances y compartimos hábitos responsables, podemos aprovechar los beneficios de la tecnología y cuidar mejor el planeta.")
    st.success("Nuestro compromiso: innovar sin olvidar que dependemos de la naturaleza.")

st.sidebar.divider()
st.sidebar.caption("Proyecto escolar · Cuatro revoluciones industriales")
