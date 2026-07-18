import streamlit as st

# Configuración de la página (Título de la pestaña y tema oscuro por defecto)
st.set_page_config(
    page_title="LoL Build Scout",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# --- BASE DE DATOS MOCK ACTUALIZADA (Más Campeones para Low ELO) ---
# Esta estructura es la que Gemini te actualizará cada parche.
builds_db = {
    "Garen": {
        "icono": "https://ddragon.leagueoflegends.com/cdn/14.12.1/img/champion/Garen.png",
        "Top": {
            "Tranquilo": {
                "runas": ["Aliento del Agónico", "Demoler", "Fuerzas Renovadas", "Sobrecrecimiento", "Faja de Flujo de Maná (Situacional)"],
                "mítica_core": "Guantelete de Fuego Escarchado",
                "objetos": ["Coraza del Hombre Muerto", "Malla de Espinas", "Rostro Espiritual", "Tabis de Acero"],
                "habilidades": "Q > W > E",
                "consejo": "Fócate en farmear. Sé inmatable. Push y quédate cerca de tu equipo.",
                "color_accent": "#add8e6" # Azul claro
            },
            "Normal": {
                "runas": ["Conquistador", "Triunfo", "Leyenda: Tenacidad", "Golpe de Gracia", "Celeridad"],
                "mítica_core": "Rompeavances",
                "objetos": ["Cuchilla Negra", "Calibrador de Sterak", "Coraza del Hombre Muerto", "Botas de Mercurio"],
                "habilidades": "Q > E > W",
                "consejo": "Trades cortos con Q. Únete a peleas para aguantar y hacer daño.",
                "color_accent": "#f0e68c" # Amarillo suave
            },
            "Agresivo": {
                "runas": ["Conquistador", "Triunfo", "Leyenda: Tenacidad", "Último Esfuerzo", "Celeridad"],
                "mítica_core": "Rompeavances (Velocidad)",
                "objetos": ["Cuchilla Negra", "Filo de la Cordura", "Danza de la Muerte", "Botas de Berserker"],
                "habilidades": "Q > E > W",
                "consejo": "¡Sin miedo! Q para silenciar, luego E. Push líneas y busca duelos.",
                "color_accent": "#ff6347" # Rojo tomate
            }
        }
    },
    "Seraphine": {
        "icono": "https://ddragon.leagueoflegends.com/cdn/14.12.1/img/champion/Seraphine.png",
        "Sup": {
            "Tranquilo": {
                "runas": ["Aery", "Banda de Maná", "Trascendencia", "Señor de la Tormenta", "Guardián Zombie"],
                "mítica_core": "Renovación de Piedra Lunar",
                "objetos": ["Putrificador Tecnoquímico", "Redención", "Crisol de Mikael", "Botas de Jonias"],
                "habilidades": "E > W > Q",
                "consejo": "Tú eres la utilidad. Mantén a tu equipo vivo. Usa tu R en peleas grandes.",
                "color_accent": "#ffb6c1" # Rosa claro
            },
            "Normal": {
                "runas": ["Aery", "Banda de Maná", "Trascendencia", "Señor de la Tormenta", "Golpe Bajo"],
                "mítica_core": "Canto de Guerra de Shurelya",
                "objetos": ["Cetro de Cristal de Rylai", "Putrificador Tecnoquímico", "Morellonomicon", "Botas Hechicero"],
                "habilidades": "Q > E > W",
                "consejo": "Equilibrio entre daño y utilidad. Rylai es clave para los slows con E.",
                "color_accent": "#e6e6fa" # Lavanda
            },
            "Agresivo": {
                "runas": ["Cometa Arcano", "Banda de Maná", "Trascendencia", "Piroláser", "Impacto Súbito"],
                "mítica_core": "Angustia de Liandry",
                "objetos": ["Abrazo Demoniaco", "Rabadon", "Llamada del Verdugo (Situacional)", "Botas Hechicero"],
                "habilidades": "Q > E > W",
                "consejo": "¡Daño masivo! Tú eres el carry AP de apoyo. Pockea sin parar con Q.",
                "color_accent": "#ff69b4" # Rosa fuerte
            }
        }
    },
    "Lux": {
        "icono": "https://ddragon.leagueoflegends.com/cdn/14.12.1/img/champion/Lux.png",
        "Sup": {
            "Tranquilo": {
                "runas": ["Aery", "Banda de Maná", "Trascendencia", "Piroláser", "Guardián Zombie"],
                "mítica_core": "Mandato Imperial",
                "objetos": ["Cetro de Cristal de Rylai", "Morellonomicon", "Redención (Situacional)", "Botas Hechicero"],
                "habilidades": "E > Q > W",
                "consejo": "Equilibrio. Pockea con E, protege con W, y usa tu R para daño de lejos.",
                "color_accent": "#fffacd" # Amarillo claro
            },
            "Normal": {
                "runas": ["Cometa Arcano", "Banda de Maná", "Trascendencia", "Piroláser", "Impacto Súbito"],
                "mítica_core": "Tempestad de Luden",
                "objetos": ["Abrazo del Serafín", "Rabadon", "Báculo del Vacío (Situacional)", "Botas Hechicero"],
                "habilidades": "Q > E > W",
                "consejo": "Busca kills. Tu combo Q+E+R debe deletear. Tú eres el carry.",
                "color_accent": "#fff8dc" # Crema
            },
            "Agresivo": {
                "runas": ["Cometa Arcano", "Banda de Maná", "Trascendencia", "Piroláser", "Sabor a Sangre"],
                "mítica_core": "Tempestad de Luden",
                "objetos": ["Mejai (Situacional)", "Rabadon", "Llamada del Verdugo", "Botas Hechicero"],
                "habilidades": "Q > E > W",
                "consejo": "¡Agresividad pura! Busca dominar la línea y el mapa con kills. Eres el carry principal.",
                "color_accent": "#ffd700" # Oro
            }
        },
        "Mid": {
            "Normal": {
                "runas": ["Cometa Arcano", "Banda de Maná", "Trascendencia", "Piroláser", "Faja de Maná"],
                "mítica_core": "Tempestad de Luden",
                "objetos": ["Abrazo del Serafín", "Rabadon", "Báculo del Vacío", "Botas Hechicero"],
                "habilidades": "Q > E > W",
                "consejo": "Push y roamea. Busca kills en otras líneas. Tú eres el carry central.",
                "color_accent": "#fff8dc" # Crema
            }
        }
    }
    # Podremos añadir más campeones aquí siguiendo la misma estructura.
}

# --- TÍTULO Y CABECERA ---
# Replicando el título y la versión de la imagen
st.markdown("<h1 style='text-align: center; color: #40e0d0;'>LoL Build Scout</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 0.8em; color: gray;'>Versión Parche: 14.12 - Guía Low ELO (v2.0)</p>", unsafe_allow_html=True)
st.markdown("---")

# --- PASO 1 Y 2: SELECTORES (Mejorados) ---
# Replicando la sección de búsqueda y rol
with st.container():
    st.subheader("Paso 1 y 2: Selección")
    col1, col2 = st.columns([2, 1])

    with col1:
        # Selector de Campeón con autocompletado y ordenado alfabéticamente
        champion_list = sorted(list(builds_db.keys()))
        campeon_nombre = st.selectbox("Buscar campeón...", champion_list, index=0, help="Empieza a escribir el nombre del campeón")

    with col2:
        # Una vez elegido el campeón, mostramos sus roles disponibles
        champion_data = builds_db[campeon_nombre]
        roles_disponibles = list(champion_data.keys())
        roles_disponibles.remove("icono") # Quitamos la clave del icono de la lista
        rol_seleccionado = st.selectbox("Rol", roles_disponibles, index=0)

# Datos del campeón seleccionado
build_data = champion_data[rol_seleccionado]
icono_url = champion_data["icono"]

# Mostrar icono y nombre del campeón (estilizado como en la imagen)
st.markdown(f"<div style='text-align: center; margin-top: 20px;'><img src='{icono_url}' width='100' style='border-radius: 50%; border: 3px solid #f0e68c;'><h2>{campeon_nombre} - {rol_seleccionado}</h2></div>", unsafe_allow_html=True)

# --- PASO 3: ESTILO DE JUEGO (Tu Idea Brillante) ---
st.markdown("---")
st.subheader("Paso 3: Tu Estilo de Juego")

# Usamos st.tabs para replicar los tres botones selectores de la imagen de forma interactiva
# Manejamos si el campeón tiene menos estilos definidos
available_styles = list(build_data.keys())
tabs = st.tabs([f"{'🛡️ ' if s=='Tranquilo' else '⚖️ ' if s=='Normal' else '🪓 '} {s}" for s in available_styles])

# Función para mostrar la build
def mostrar_build(data_estilo):
    st.markdown(f"<h3 style='color: {data_estilo['color_accent']}; text-align: center;'>Build {data_estilo['mítica_core']}</h3>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1, 1, 1])
    with c1:
        st.write("**Runas Clave:**")
        for runa in data_estilo['runas']:
            st.write(f"- {runa}")
    with c2:
        st.write("**Objetos Core:**")
        st.write(f"- {data_estilo['mítica_core']} (Core)")
        for obj in data_estilo['objetos'][:-1]: # Todos menos el último
            st.write(f"- {obj}")
    with c3:
        st.write("**Botas:**")
        st.write(f"- {data_estilo['objetos'][-1]}") # Tomamos el último objeto
        st.write("**Habilidades:**")
        st.write(f"- `{data_estilo['habilidades']}`")

    # Replicando el cuadro de consejo específico Low ELO de la imagen
    st.info(f"💡 **Consejo Hierro/Bronce:** {data_estilo['consejo']}")

# Lógica dinámica para cada Tab
for tab, style_name in zip(tabs, available_styles):
    with tab:
        mostrar_build(build_data[style_name])

# --- PIE DE PÁGINA ---
st.markdown("---")
st.markdown("<p style='text-align: center; color: gray;'>Una mini app creada por amigos para salir de Hierro. ¡Buena suerte en la Grieta!</p>", unsafe_allow_html=True)
