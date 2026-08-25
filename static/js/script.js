/* Obtiene el token CSRF que Django deja en la cookie para peticiones seguras. */
function obtenerCookie(nombre) {
    const cookies = document.cookie.split(';');
    const cookie = cookies.find((item) => item.trim().startsWith(`${nombre}=`));
    return cookie ? decodeURIComponent(cookie.split('=')[1]) : '';
}

/* Muestra una notificacion temporal al usuario. */
function mostrarToast(mensaje, esError = false) {
    const toast = document.querySelector('#toast');
    if (!toast) return;
    toast.textContent = mensaje;
    toast.style.borderColor = esError ? '#d9534f' : '#e76f51';
    toast.classList.add('visible');
    window.setTimeout(() => toast.classList.remove('visible'), 4200);
}

/* Filtra las tarjetas instantaneamente por los atributos de datos del HTML. */
function configurarFiltros() {
    const filtros = document.querySelectorAll('[data-filter-control]');
    const tarjetas = document.querySelectorAll('[data-pet-card]');
    filtros.forEach((filtro) => filtro.addEventListener('input', () => {
        const tipo = document.querySelector('[name="tipo_filtro"]')?.value || '';
        const edad = document.querySelector('[name="edad_filtro"]')?.value || '';
        const tamano = document.querySelector('[name="tamano_filtro"]')?.value || '';
        const ubicacion = (document.querySelector('[name="ubicacion_filtro"]')?.value || '').toLowerCase();
        tarjetas.forEach((tarjeta) => {
            const coincide = (!tipo || tarjeta.dataset.tipo === tipo)
                && (!edad || tarjeta.dataset.edad === edad)
                && (!tamano || tarjeta.dataset.tamano === tamano)
                && (!ubicacion || tarjeta.dataset.ubicacion.includes(ubicacion));
            tarjeta.hidden = !coincide;
        });
    }));
}

/* Abre el modal y selecciona la mascota desde cualquier boton del catalogo. */
function configurarModal() {
    const modal = document.querySelector('#adoption-modal');
    if (!modal) return;
    document.querySelectorAll('[data-open-adoption]').forEach((boton) => boton.addEventListener('click', () => {
        modal.classList.add('open');
        modal.querySelector('[name="mascota"]').value = boton.dataset.openAdoption;
        modal.querySelector('[name="nombre_solicitante"]').focus();
    }));
    modal.querySelectorAll('[data-close-modal]').forEach((boton) => boton.addEventListener('click', () => modal.classList.remove('open')));
}

/* Valida el telefono y envia la solicitud como JSON al endpoint DRF. */
function configurarSolicitud() {
    const formulario = document.querySelector('#adoption-form');
    if (!formulario) return;
    formulario.addEventListener('submit', async (evento) => {
        evento.preventDefault();
        const datos = Object.fromEntries(new FormData(formulario));
        const telefonoValido = /^[0-9()+\- .]{7,30}$/.test(datos.telefono);
        if (!telefonoValido || !datos.vivienda || datos.compromiso_esterilizacion !== 'true') {
            mostrarToast('Completa un telefono valido, vivienda y compromiso de esterilizacion.', true);
            return;
        }
        try {
            const respuesta = await fetch('/api/solicitudes/', { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-CSRFToken': obtenerCookie('csrftoken') }, body: JSON.stringify(datos) });
            if (!respuesta.ok) throw new Error('La API rechazo la solicitud.');
            formulario.reset();
            document.querySelector('#adoption-modal').classList.remove('open');
            mostrarToast('Solicitud enviada. El refugio se pondra en contacto contigo.');
        } catch (error) {
            mostrarToast(error.message, true);
        }
    });
}

/* Inicializa todas las interacciones cuando el documento ya esta disponible. */
document.addEventListener('DOMContentLoaded', () => { configurarFiltros(); configurarModal(); configurarSolicitud(); });
