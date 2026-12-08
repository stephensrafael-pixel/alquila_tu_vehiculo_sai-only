import streamlit as st
from datetime import date, time, datetime
from io import BytesIO
from decimal import Decimal, ROUND_HALF_UP
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import cm
import html

st.set_page_config(
    page_title="Alquila Tu Vehículo SAI",
    page_icon="🚗",
    layout="wide"
)


# ---------- ESTILOS PERSONALIZADOS ----------
st.markdown("""
<style>

/* =====================================
   FONDO GENERAL GRIS OSCURO
===================================== */

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: #24272B !important;
    color: #FFFFFF !important;
}

/* Fondo del encabezado */
[data-testid="stHeader"] {
    background-color: #24272B !important;
}

/* =====================================
   PANEL LATERAL
===================================== */

[data-testid="stSidebar"] {
    background-color: #1B1E22 !important;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* =====================================
   TEXTOS GENERALES BLANCOS
===================================== */

p, label, li,
[data-testid="stMarkdownContainer"] p {
    color: #FFFFFF !important;
}

/* =====================================
   TÍTULOS AMARILLOS
===================================== */

h1, h2, h3, h4, h5, h6 {
    color: #FFD43B !important;
    font-weight: 700 !important;
}

/* Subtítulos azules */
.stCaption,
[data-testid="stCaption"],
[data-testid="stMetricLabel"] {
    color: #74C0FC !important;
}

/* =====================================
   ENCABEZADO PRINCIPAL
===================================== */

.hero {
    padding: 1.5rem;
    border-radius: 14px;
    background: linear-gradient(
        115deg,
        #102A43,
        #176B87
    );
    margin-bottom: 1rem;
    border: 1px solid #339AF0;
}

.hero h1 {
    margin: 0;
    color: #FFD43B !important;
    font-weight: 800;
}

.hero p {
    margin: .35rem 0 0 0;
    color: #FFFFFF !important;
    font-size: 16px;
}

/* =====================================
   FORMULARIOS Y CAMPOS DE ENTRADA
===================================== */

[data-testid="stForm"] {
    background-color: #2B3035 !important;
    border: 1px solid #495057 !important;
    border-radius: 12px;
    padding: 1rem;
}

/* Campos de texto: Fondo blanco y letras negras */
div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea,
[data-testid="stDateInput"] input,
[data-testid="stTimeInput"] input,
[data-testid="stNumberInput"] input {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    caret-color: #000000 !important;
    border: 1px solid #74C0FC !important;
    border-radius: 7px !important;
}

/* Texto general de los inputs */
input, textarea {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Texto de ejemplo (placeholder) en gris oscuro para que sea legible */
input::placeholder,
textarea::placeholder {
    color: #6C757D !important;
    -webkit-text-fill-color: #6C757D !important;
    opacity: 1 !important;
}

/* Listas desplegables: Fondo blanco y letras negras */
div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border: 1px solid #74C0FC !important;
}

div[data-baseweb="select"] * {
    color: #000000 !important;
}

/* =====================================
   MÉTRICAS
===================================== */

[data-testid="stMetric"] {
    background-color: #343A40 !important;
    border: 1px solid #495057;
    border-radius: 10px;
    padding: 15px;
}

[data-testid="stMetricValue"] {
    color: #FFD43B !important;
    font-weight: bold;
}

[data-testid="stMetricLabel"] {
    color: #74C0FC !important;
}

/* =====================================
   BOTONES AMARILLOS
===================================== */

div.stButton > button,
div.stDownloadButton > button,
[data-testid="stFormSubmitButton"] button {

    background-color: #FFD43B !important;
    color: #17212B !important;

    border: 1px solid #74C0FC !important;
    border-radius: 8px !important;

    font-weight: 800 !important;
    min-height: 3rem;

    transition: 0.3s;
}

/* Efecto al pasar el mouse */
div.stButton > button:hover,
div.stDownloadButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {

    background-color: #FFE066 !important;
    color: #102A43 !important;
    border: 1px solid #FFFFFF !important;
}

/* Botón de registro */
div.stButton > button[kind="primary"],
[data-testid="stFormSubmitButton"] button {
    width: 100%;
}

/* =====================================
   MENSAJES Y NOTIFICACIONES
===================================== */

[data-testid="stAlert"] {
    border-radius: 9px;
}

/* =====================================
   SEPARADORES
===================================== */

hr {
    border-color: #5C6770 !important;
}

/* =====================================
   TABLAS
===================================== */

[data-testid="stTable"] {
    background-color: #343A40 !important;
    color: #FFFFFF !important;
}

/* =====================================
   TEXTO INFORMATIVO FINAL
===================================== */

[data-testid="stCaption"] {
    color: #74C0FC !important;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)



header_left, header_right = st.columns([4, 1], vertical_alignment="center")
with header_left:
    st.markdown("""
    <div class="hero">
      <h1>🚗 ALQUILA TU VEHÍCULO SAI</h1>
      <p>Registro y control de alquiler de vehículos</p>
    </div>
    """, unsafe_allow_html=True)
with header_right:
    st.image("mula Can-am.jpeg", caption="Vehículos disponibles", use_container_width=True)

st.info("Complete los datos del cliente, responsable y vehículo. Configure las tarifas y pulse REGISTRAR para generar el comprobante PDF.")

def money(value):
    return f"${value:,.0f} COP".replace(",", ".")

def calculate_duration(start, end):
    seconds = (end - start).total_seconds()
    if seconds <= 0:
        return None
    total_hours = seconds / 3600
    days = int(total_hours // 24)
    remaining_hours = total_hours - days * 24
    # Para facturación por horas, se redondea cualquier fracción a la hora siguiente.
    billable_hours = int(total_hours) if total_hours.is_integer() else int(total_hours) + 1
    # Para facturación por días, cualquier fracción de día cuenta como un día adicional.
    billable_days = int(total_hours // 24) if total_hours % 24 == 0 else int(total_hours // 24) + 1
    return {
        "total_hours": total_hours,
        "days_exact": days,
        "remaining_hours": remaining_hours,
        "billable_hours": billable_hours,
        "billable_days": billable_days
    }

def build_pdf(data):
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=letter,
        rightMargin=1.7*cm, leftMargin=1.7*cm,
        topMargin=1.5*cm, bottomMargin=1.5*cm
    )
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "CustomTitle", parent=styles["Title"], alignment=TA_CENTER,
        textColor=colors.HexColor("#123b56"), fontSize=18, spaceAfter=5
    )
    subtitle = ParagraphStyle(
        "Subtitle", parent=styles["Normal"], alignment=TA_CENTER,
        textColor=colors.HexColor("#477184"), fontSize=9, spaceAfter=16
    )
    section = ParagraphStyle(
        "Section", parent=styles["Heading2"], textColor=colors.HexColor("#176b87"),
        fontSize=11, spaceBefore=10, spaceAfter=6
    )
    story = [
        Paragraph("ALQUILA TU VEHÍCULO SAI", title_style),
        Paragraph("COMPROBANTE DE REGISTRO DE ALQUILER", subtitle),
        Paragraph(f"<b>Número de registro:</b> {html.escape(data['record_id'])}", styles["Normal"]),
        Paragraph(f"<b>Fecha de registro:</b> {html.escape(data['registered_at'])}", styles["Normal"]),
        Spacer(1, 8),
        Paragraph("1. INFORMACIÓN DEL CLIENTE", section)
    ]

    def add_table(rows, widths=None):
        t = Table(rows, colWidths=widths or [5.2*cm, 11.2*cm])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (0,-1), colors.HexColor("#eaf2f7")),
            ("TEXTCOLOR", (0,0), (-1,-1), colors.HexColor("#1d2d3a")),
            ("FONTNAME", (0,0), (-1,-1), "Helvetica"),
            ("FONTSIZE", (0,0), (-1,-1), 9),
            ("GRID", (0,0), (-1,-1), 0.45, colors.HexColor("#c8d6df")),
            ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
            ("LEFTPADDING", (0,0), (-1,-1), 8),
            ("RIGHTPADDING", (0,0), (-1,-1), 8),
            ("TOPPADDING", (0,0), (-1,-1), 7),
            ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ]))
        story.append(t)

    add_table([
        ["Nombre completo", data["client_name"]],
        ["Cédula", data["cedula"]],
        ["Celular", data["phone"]],
        ["Correo electrónico", data["email"]],
    ])
    story.append(Paragraph("2. PERSONA RESPONSABLE DEL ALQUILER", section))
    add_table([["Nombre completo", data["lessor_name"]]])
    story.append(Paragraph("3. INFORMACIÓN DEL VEHÍCULO", section))
    add_table([
        ["Modelo", data["vehicle_model"]],
        ["Placa", data["plate"]],
    ])
    story.append(Paragraph("4. PERÍODO DEL ALQUILER", section))
    add_table([
        ["Fecha y hora de entrega", data["start"]],
        ["Fecha y hora de devolución", data["end"]],
        ["Duración", data["duration"]],
        ["Modalidad seleccionada", data["billing_mode"]],
    ])
    story.append(Paragraph("5. LIQUIDACIÓN DEL ALQUILER", section))
    add_table([
        ["Tarifa por día", money(data["daily_rate"])],
        ["Tarifa por hora", money(data["hourly_rate"])],
        ["Estimado si se cobra por días", money(data["daily_total"])],
        ["Estimado si se cobra por horas", money(data["hourly_total"])],
        ["TOTAL A PAGAR", money(data["selected_total"])],
    ])
    story.append(Spacer(1, 15))
    story.append(Paragraph(
        "Observaciones: ______________________________________________________________",
        styles["Normal"]
    ))
    story.append(Spacer(1, 28))
    signatures = Table([
        ["_______________________________", "_______________________________"],
        ["Firma del cliente", "Firma de quien entrega el vehículo"]
    ], colWidths=[8.2*cm, 8.2*cm])
    signatures.setStyle(TableStyle([
        ("ALIGN", (0,0), (-1,-1), "CENTER"),
        ("FONTSIZE", (0,0), (-1,-1), 9),
        ("TOPPADDING", (0,0), (-1,-1), 5),
    ]))
    story.append(signatures)
    story.append(Spacer(1, 12))
    story.append(Paragraph(
        "Este documento es un comprobante de registro. Verifique los datos y las condiciones "
        "del alquiler antes de firmar.",
        ParagraphStyle("Foot", parent=styles["Normal"], fontSize=8,
                       textColor=colors.grey, alignment=TA_CENTER)
    ))
    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()

# ---------- Formulario ----------
with st.form("rental_form", clear_on_submit=False):
    st.subheader("👤 Datos del cliente")
    c1, c2 = st.columns(2)
    with c1:
        client_first = st.text_input("Nombres del cliente *")
        cedula = st.text_input("Número de cédula *")
        phone = st.text_input("Número de celular *")
    with c2:
        client_last = st.text_input("Apellidos del cliente *")
        email = st.text_input("Correo electrónico *")

    st.divider()
    st.subheader("🧑‍💼 Persona que realiza el alquiler")
    lessor_first = st.text_input("Nombres y apellidos de quien alquila / entrega el vehículo *")

    st.divider()
    st.subheader("🚘 Datos del vehículo")
    v1, v2 = st.columns(2)
    with v1:
        vehicle_model = st.text_input("Modelo del vehículo *", placeholder="Ej. Toyota Corolla 2022")
    with v2:
        plate = st.text_input("Placa del vehículo *", placeholder="Ej. ABC123")

    st.divider()
    st.subheader("📅 Fechas y horas del alquiler")
    d1, d2 = st.columns(2)
    with d1:
        start_date = st.date_input("Fecha de entrega", value=date.today())
        start_time = st.time_input("Hora de entrega", value=time(8, 0))
    with d2:
        end_date = st.date_input("Fecha de devolución", value=date.today())
        end_time = st.time_input("Hora de devolución", value=time(18, 0))

    st.divider()
    st.subheader("💰 Tarifas y forma de cobro")
    r1, r2, r3 = st.columns(3)
    with r1:
        daily_rate = st.number_input("Precio por día (COP)", min_value=0, value=150000, step=10000)
    with r2:
        hourly_rate = st.number_input("Precio por hora (COP)", min_value=0, value=15000, step=1000)
    with r3:
        billing_mode = st.selectbox("Modalidad de cobro", ["Por días", "Por horas"])

    submitted = st.form_submit_button("📝 REGISTRAR", type="primary")

if submitted:
    required = {
        "Nombres del cliente": client_first,
        "Apellidos del cliente": client_last,
        "Cédula": cedula,
        "Celular": phone,
        "Correo": email,
        "Persona responsable": lessor_first,
        "Modelo": vehicle_model,
        "Placa": plate
    }
    missing = [label for label, value in required.items() if not value.strip()]
    if missing:
        st.error("Complete los campos obligatorios: " + ", ".join(missing))
    elif "@" not in email or "." not in email.split("@")[-1]:
        st.error("Ingrese un correo electrónico válido.")
    else:
        start_dt = datetime.combine(start_date, start_time)
        end_dt = datetime.combine(end_date, end_time)
        duration = calculate_duration(start_dt, end_dt)
        if duration is None:
            st.error("La fecha y hora de devolución deben ser posteriores a la entrega.")
        elif daily_rate <= 0 or hourly_rate <= 0:
            st.error("Las tarifas por día y por hora deben ser mayores que cero.")
        else:
            daily_total = duration["billable_days"] * daily_rate
            hourly_total = duration["billable_hours"] * hourly_rate
            selected_total = daily_total if billing_mode == "Por días" else hourly_total
            record_id = datetime.now().strftime("SAI-%Y%m%d-%H%M%S")
            duration_text = (
                f"{duration['total_hours']:.1f} horas "
                f"({duration['billable_days']} día(s) facturable(s) / "
                f"{duration['billable_hours']} hora(s) facturable(s))"
            )
            data = {
                "record_id": record_id,
                "registered_at": datetime.now().strftime("%d/%m/%Y %H:%M"),
                "client_name": f"{client_first.strip()} {client_last.strip()}",
                "cedula": cedula.strip(),
                "phone": phone.strip(),
                "email": email.strip(),
                "lessor_name": lessor_first.strip(),
                "vehicle_model": vehicle_model.strip(),
                "plate": plate.strip().upper(),
                "start": start_dt.strftime("%d/%m/%Y %I:%M %p"),
                "end": end_dt.strftime("%d/%m/%Y %I:%M %p"),
                "duration": duration_text,
                "billing_mode": billing_mode,
                "daily_rate": daily_rate,
                "hourly_rate": hourly_rate,
                "daily_total": daily_total,
                "hourly_total": hourly_total,
                "selected_total": selected_total
            }
            pdf_bytes = build_pdf(data)
            st.session_state["last_pdf"] = pdf_bytes
            st.session_state["last_record_id"] = record_id
            st.session_state["last_total"] = selected_total
            st.success(f"¡Registro creado correctamente! Número: {record_id}")
            st.subheader("Resumen del alquiler")
            a, b, c = st.columns(3)
            a.metric("Duración", f"{duration['total_hours']:.1f} horas")
            b.metric("Total por días", money(daily_total))
            c.metric("Total por horas", money(hourly_total))
            st.metric("TOTAL SEGÚN MODALIDAD SELECCIONADA", money(selected_total))
            st.download_button(
                "📄 DESCARGAR REGISTRO EN PDF",
                data=pdf_bytes,
                file_name=f"Registro_Alquiler_{record_id}.pdf",
                mime="application/pdf",
                type="primary"
            )

if "last_pdf" in st.session_state and not submitted:
    st.success(f"Último registro generado: {st.session_state['last_record_id']}")
    st.download_button(
        "📄 DESCARGAR ÚLTIMO REGISTRO PDF",
        data=st.session_state["last_pdf"],
        file_name=f"Registro_Alquiler_{st.session_state['last_record_id']}.pdf",
        mime="application/pdf"
    )

st.caption("Alquila Tu Vehículo SAI · Los valores de las tarifas son configurables antes de registrar cada alquiler.")
