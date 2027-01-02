#!/usr/bin/env python3
"""Pruebas de Control Mensual (Playwright).

Uso:  python3 tests.py [ruta/index.html] [carpeta_capturas]
Abre el archivo local (file://), en 390x844 y 1280x900, claro y oscuro, y verifica:
  - sin errores de consola ni de página
  - sin scroll horizontal (scrollWidth == ancho)
  - recorrer pestañas, tildar un pago, cargar un movimiento, cerrar un mes
  - migración: datos con formato v1.0 (sin esquema) se leen sin perder nada
  - novedades / versión
  - (v4.25) medio de pago (`medios`): limpieza, alta, fila, recuadro de tarjeta, búsqueda, hoja con Deshacer, Repetir, cierre, CSV
  - (v4.24) etiquetas (`etiquetas`): limpieza, # en la descripción, hoja del movimiento, filtro, Repetir, hoja «Etiquetas», cierre, CSV
  - (v4.20) resumen anual del consultorio (`consanual`): 12 meses del año, mes repetido, aprox., totales, por quién paga, CSV con coma
    decimal y descarga, años, menú, desde «Resultado del consultorio», ocultar montos; 390/1280 claro/oscuro
  - (v4.19) resultado del consultorio mes a mes (`consres`): cálculo con meses nuevos (detalle.amb) y viejos (aprox.), promedio, mejor
    y peor, vacío, cierre que guarda detalle.amb, Historial, recarga, menú, ida y vuelta, ocultar montos; 390/1280 claro/oscuro
  - (v4.14) cobros sueltos (`cobros`): limpieza, alta con ingreso nuevo, lo ya anotado se conserva, pendiente que no suma, «Ya lo cobré»,
    cambiar, quitar, Deshacer, recarga, historial, CSV, informe, cierre con pendientes que pasan al mes nuevo
  - (v4.12) leer facturas en PDF (`lectura`): lector propio (flate, object streams, ToUnicode, ASCII85), etiquetas, clave, escaneado,
    muchos totales, hoja para elegir, Deshacer, recarga
  - (v4.11) ficha del proveedor (`ficha`): limpieza, ficha arriba, Copiar, Pagar en línea, Llamar, Deshacer, respaldo
  - (v1.3) doble copia IndexedDB + localStorage: espejo, recuperación si se borra localStorage,
    gana la copia más nueva, datos v1.2 (solo localStorage) pasan a IndexedDB sin pérdida
  - (v4.1) recibos de sueldo (`recibos`): esquema 5, alta con archivo, faltantes, repetido, visor, descarga, Deshacer
  - (v4.4) evolución del neto por empleador (`recibo_evo`): serie por mes, cortes, bruto, resumen, abrir desde un punto, privado
  - (v4.2) importar varios recibos (`importar`): lectura de empleador y mes de los nombres (formatos del Drive), lista
    con repetidos y ya cargados destildados, archivo que no es PDF, «Completar» los vacíos, errores por fila, se suma
    al recibo sin archivo, IndexedDB, Deshacer todo, recarga; 390 claro y 1280 oscuro
  - (v4.6) servicios mes a mes (`servicios`): serie de costo y consumo, Análisis, hoja de la factura, tocar una barra, privado
  - (v3.9) datos de la factura (`factura`): limpieza, hoja, validación, día de vencimiento, Deshacer, Volver, recarga, cierre de mes
  - (v1.4) aviso de respaldo: aparece con datos viejos sin respaldo, «Descargar» lo apaga y anota la fecha,
    «Más tarde» lo pospone 3 días, vuelve a los 7 días, no aparece en instalación nueva
  - (v1.5) respaldo como texto: «Copiar respaldo» copia al portapapeles y anota la fecha; «Pegar respaldo»
    restaura (con texto alrededor), migra uno v1.0, rechaza texto incompleto/ajeno con mensaje en línea
    sin tocar los datos, guarda 'pre-restauracion' antes de reemplazar; 390/1280 claro/oscuro
  - (v1.6) «Deshacer» en el aviso al eliminar gasto fijo, ingreso, movimiento o mes del historial: vuelve
    a su lugar con su estado (pagado/real), queda en IndexedDB, vence a los 6 s; 390/1280 claro/oscuro
  - (v1.7) validación en línea: lector de montos (miles, centavos, 1500.50, negativos, letras, 12,500, cifras
    absurdas), errores por campo sin guardar (gasto, ingreso, movimiento, nombre del mes), se limpian al
    escribir, avisos de cifras raras con «Guardar/Agregar igual»; 390 claro y 1280 oscuro
  - (v1.8) accesibilidad: contraste AA de todo texto visible (4 pestañas, historial abierto, menú, vencimientos),
    botones con nombre, campos con etiqueta, filas y meses con Tab + Enter/Espacio, foco visible, hojas como
    diálogo (fondo inerte, Tab no se escapa, Escape cierra y el foco vuelve), tildar con teclado conserva el
    foco, Ctrl+Z deshace; 390/1280 claro/oscuro
  - (v1.9) redibujo fino: al tildar gasto o ingreso la fila es el mismo nodo, no se mueve el scroll ni la fila,
    la barra «Pagado» es el mismo nodo (anima); filtro «Pendientes» quita solo esa fila; borrar un movimiento
    conserva los nodos de los demás; lo escrito en «Registrar gasto» sobrevive a un redibujo y se vacía al
    agregar; cambiar de pestaña sigue andando; 390/1280 claro/oscuro
  - (v2.0) calendario del mes en «Gastos fijos»: la lista sigue siendo la vista por defecto; grilla que arranca
    en lunes, con los días del mes; puntos por estado (pagado, pendiente, vence pronto, vencido) calculados con
    la fecha de hoy; día 31 en un mes de 30 cae el último día; tocar un día muestra sus gastos y se pueden tildar
    ahí (mismo nodo, guardado); «Sin día de vencimiento» lista los que no tienen día; flechas del teclado;
    nombres para lectores de pantalla; contraste AA; datos sin cambios; 390/1280 claro/oscuro
  - (v2.1) aviso de vencimientos en Resumen (fecha fija con el reloj de Playwright): vencido, hoy y próximos 3
    días, sin pagados ni lejanos ni sin día; título y total; orden; «Pagado» desde el aviso guarda y se deshace;
    «Ver en el calendario» abre el día de hoy; no aparece en otro mes; día 31 en mes de 30 vence el 30 (también
    la etiqueta de la fila); contraste AA; 390/1280 claro/oscuro
  - (v2.2) exportar vencimientos a .ics (fecha fija): botón en el calendario y en el menú; hoja con aviso y
    «Qué gastos»; vista previa que cambia; descarga con un VEVENT por gasto sin pagar (todo el día, UID estable,
    31→30, DTEND al día siguiente), VALARM según el aviso elegido (y ninguno en «Sin aviso» o pagados), CRLF,
    líneas de ≤75 octetos, texto escapado; «Todos» suma los pagados; la elección queda en meta.ics y se
    recuerda al recargar; sin días → mensaje sin descarga; datos sin cambios; contraste AA; 390/1280 claro/oscuro
  - (v2.3) «Agregar a Google Calendar» en la hoja de cada gasto fijo (fecha fija): enlace a calendar.google.com
    (action=TEMPLATE, todo el día, 31→30, título con monto real o estimado, detalles con categoría, estado y nota),
    abre en pestaña nueva; usa lo escrito sin guardar; sin día → oculto con indicación; gasto nuevo; datos sin
    cambios; contraste AA; 390/1280 claro/oscuro
  - (v2.4) avisos del navegador (Notification simulada, fecha fija): enlace en el aviso de vencimientos y opción en
    el menú; activar pide permiso, guarda meta.notif y muestra la notificación (título y total); una sola por día
    (al recargar no repite; al día siguiente sí; al volver a la app con visibilitychange); permiso negado → mensaje
    en línea; bloqueadas o sin soporte → sin enlace e instrucciones; «Probar» y «Desactivar»; otro mes sin aviso;
    datos sin cambios; contraste AA; 390/1280 claro/oscuro
  - (v2.5) anticipación del aviso (1, 3, 5 o 7 días; fecha fija): por defecto 3; opción en el menú, enlace en el
    aviso y en la hoja de notificaciones; vista previa que cambia al elegir (también con flechas del teclado);
    «Guardar» deja meta.aviso y cambia el aviso, el estado «pronto» del calendario, el texto de las notificaciones
    y lo que notifica; «Cancelar» no cambia nada; se recuerda al recargar; meta sin la preferencia o con un valor
    inválido usa 3; otro mes lo explica; datos sin cambios; contraste AA; 390/1280 claro/oscuro
  - (v2.6) frecuencia de cada gasto (esquema 2; fecha fija): datos del esquema 1 migran a «mensual» sin perder nada
    (copia pre-migración, totales iguales); hoja con Frecuencia y «Se paga en» (oculto si es mensual), texto con los
    meses y el próximo pago, «Estimado por pago», sin «Real este mes» si no toca; un trimestral que no toca no suma,
    no está en el Resumen, el calendario ni el aviso, y se ve aparte en Gastos fijos con «Próximo: enero 2027»; uno
    bimestral que toca lleva su etiqueta y avisa; Google Calendar apunta al próximo pago; se recuerda al recargar;
    al cerrar el mes cambia lo que toca; respaldo del esquema 1 restaurado migra; contraste AA; 390/1280 claro/oscuro
  - (v2.7) provisión sugerida (fecha fija 15/11/2026): sin gastos no mensuales no aparece; anual 120.000 en marzo →
    10.000/mes, «faltan 4 meses», juntado 80.000; trimestral 30.001 que toca este mes → 10.001/mes y completo;
    total, orden (primero lo que toca), fila aparte «Apartá $/mes», texto de la hoja (y con lo escrito), Resumen con
    total y ahorro parejo (t.ahorro + lo que toca − provisión), «Ver detalle» lleva a la tarjeta, totales y datos
    intactos, recarga; contraste AA; 390 claro y 1280 oscuro
  - (v2.8) débito automático (esquema 3; fecha fija 15/11/2026): datos del esquema 2 migran sin débito (copia
    pre-migración, totales iguales); casilla en la hoja que se guarda; un débito con el día pasado no figura como
    vencido sino en «¿Se debitó?» (título, filas, total), con «Sí» (pagado + Deshacer), «No» (vuelve a vencido +
    Deshacer) y «Se debitaron todos»; antes del día el aviso dice «Se debita mañana»; etiquetas en las filas;
    calendario con estado «a confirmar»; otro mes sin pregunta; se recuerda al recargar; el mes nuevo arranca sin
    «No se debitó»; contraste AA; 390 claro y 1280 oscuro
  - (v2.9) orden de los gastos fijos (fecha fija 15/11/2026): «Manual» por defecto (orden de config); hoja «Orden»
    con 5 opciones; vencimiento (sin día al final; los que no tocan, por próximo pago), monto (real o estimado, de
    mayor a menor), nombre (A-Z) y categoría; con filtro «Pendientes»; se guarda en meta.orden y se recuerda al
    recargar; «Cancelar» no cambia; valor inválido → manual; «Reordenar» con flechas ↑ ↓ (clic y teclado) cambia el
    orden de config.gastos sin perder nada, primera/última flecha deshabilitadas, foco que sigue al gasto, mensaje
    de estado, se guarda en IndexedDB, «Listo» vuelve a la lista; salir con otra pestaña; opción en el menú; con
    un solo gasto no aparece; contraste AA; 390 claro y 1280 oscuro
  - (v2.10) instalar: «Instalar app» primero en Opciones; abierta como archivo → dirección web, Copiar y aviso de
    datos separados; con «beforeinstallprompt» simulado → un toque llama a prompt() y avisa; el evento se usa una
    vez; instalada (display-mode standalone simulado) → lo dice; contraste AA; 390 claro y 1280 oscuro
  - (v2.11) Resumen (esquema 4; fecha fija): migración del esquema 3 con presupuestos vacíos; presupuesto por
    categoría (barras, niveles 80/100, aviso arriba, hoja con validación y Deshacer, toast al cruzar el tope al
    registrar); ritmo del mes (disponible por día, promedio, proyección); top 5; comparación con el último mes
    cerrado; recordatorio de cierre (últimos 3 días, hoy termina, mes pasado, «Más tarde» hasta mañana);
    contraste AA; 390 claro y 1280 oscuro
  - (v2.12) movimientos (fecha fija): botón «+» flotante en todas las pestañas (sin tapar la barra) que abre
    «Registrar gasto» con validación; recuerda lo cargado (meta.movRec) para atajos que completan descripción,
    categoría y monto, sugerencias (datalist) y categoría automática; buscador sin acentos, filtro por categoría,
    «Nada coincide» + Limpiar, foco conservado al escribir; «Repetir» con fecha de hoy y Deshacer; contraste AA;
    390 claro y 1280 oscuro
  - (v2.13) gastos fijos (fecha fija): fecha de pago al tildar (fila «Pagado el d/m», se borra al destildar,
    editable en la hoja); estimado sugerido con el promedio real de los últimos 3 meses cerrados y «Usar»;
    alerta de aumento ≥10 % contra el mes pasado (fila, hoja y aviso al guardar); «Ajustar %» en bloque (todos o
    una categoría, redondeo, vista previa, validación, Deshacer); al cerrar el mes se guardan los reales;
    contraste AA; 390 claro y 1280 oscuro
  - (v3.0) experiencia (fecha fija): bienvenida solo en instalaciones nuevas («Entendido» y «Ver la guía», se
    recuerda); «Ocultar montos» (botón y menú, se recuerda; .ics y Google Calendar siguen con cifras); «Acerca de»;
    «¿Y si…?» (aumento %, gasto nuevo, recorte %, errores, no toca datos); «Informe del mes» (window.print
    simulado, contenido, cifras reales aunque estén ocultas, vista de impresión); contraste AA; 390 claro y 1280 oscuro
  - (v3.1) pagos parciales (fecha fija): bloque en la hoja del gasto; hoja «Pagos de…» con total, pagado y falta;
    validación (vacío, letras, fecha) y aviso si supera lo que falta («Guardar igual»); fila «Parcial · falta»; cuenta
    en «Pagado/Pendiente» del Resumen y en el aviso de vencimientos; al completar se tilda solo con la fecha del último
    pago; Quitar (vuelve a pendiente) y Deshacer; datos con `pagos` inválidos se limpian; recarga; mes nuevo sin pagos;
    contraste AA; 390 claro y 1280 oscuro
  - (v3.2) comprobantes (fecha fija): base interna v1 (solo 'kv') pasa a v2 con el almacén 'adj' sin perder datos;
    referencias inválidas se limpian; bloque solo en gastos que tocan; adjuntar PDF y foto (archivo en IndexedDB,
    referencia en el mes, toast con Deshacer), Ver abre el archivo, tipo no permitido y archivo de más de 15 MB con
    mensaje; Quitar con Deshacer y borrado del archivo al vencer; clip con cantidad en la fila; recarga; cierre de
    mes (queda en el historial, el mes nuevo sin adjuntos); sin IndexedDB lo explica; contraste AA; 390 claro y 1280 oscuro
  - (v3.3) ahorro: logo nuevo; recuadros de Ingresos/Gastos fijos/Variables llevan a su sección; hoja «Ahorro» (real con
    signo, nota, validación, Deshacer), compras de moneda (validación, vista previa, lo escrito se conserva, quitar y
    Deshacer, totales con meses anteriores); cierre con real y «Pasar el saldo» (historial con real, moneda y saldo; el mes
    nuevo «Traés»; sin tildar no pasa); visor de comprobantes (PDF, descarga «2026-11 Luz de prueba.pdf», Abrir, zoom de
    fotos, Volver); compresión de fotos a JPEG de 1800 px; contraste AA; 390 claro y 1280 oscuro
Sale con código 1 si algo falla. Ampliar en cada corrida con lo nuevo.
"""
import json, os, sys, pathlib
from playwright.sync_api import sync_playwright

HTML = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'index.html').resolve()
SHOTS = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else 'capturas'); SHOTS.mkdir(exist_ok=True)
URL = HTML.as_uri()
P = 'control-mensual:'
fails = []

def check(cond, msg):
    print(('  OK  ' if cond else '  FALLA ') + msg)
    if not cond: fails.append(msg)

# Datos con el formato de la v1.0 (sin 'meta' ni schemaVersion)
V10 = {
    'config': {'ingresos': [{'id': 'i1', 'nombre': 'Sanatorio', 'estimado': 1000000, 'nota': ''}],
               'gastos': [{'id': 'g1', 'nombre': 'Luz', 'estimado': 50000, 'categoria': 'servicios', 'vence': 10, 'nota': 'n'},
                          {'id': 'g2', 'nombre': 'Expensas', 'estimado': 200000, 'nota': ''}]},  # sin categoría a propósito
    'current': {'mesLabel': 'Octubre 2026', 'gastos': {'g1': {'real': 61000, 'pagado': True}, 'g2': {'real': '', 'pagado': False}},
                'ingresos': {'i1': {'real': '', 'cobrado': True}},
                'movimientos': [{'id': 'm1', 'desc': 'Súper', 'monto': 35000, 'categoria': 'comida', 'fecha': '2026-10-05', 'ts': 1}]},
    'history': [{'mesLabel': 'Septiembre 2026', 'ingresos': 900000, 'gastos': 700000, 'ahorro': 200000, 'guardado': '2026-10-01'}],
}

def new_page(b, w, h, theme=None, seed=None, fecha=None, init=None):
    ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1)
    ctx.add_init_script('window.CM_MAS_ABIERTO = true')  # (v4.0) «Más opciones» de la hoja del gasto abierto en las pruebas viejas
    if init: ctx.add_init_script(init)
    if fecha: ctx.clock.set_fixed_time(fecha)  # 'AAAA-MM-DDTHH:MM:SS' (hora local)
    # Google Fonts es el único recurso externo permitido (con respaldo del sistema): sin red, se responde vacío.
    ctx.route(lambda u: u.startswith('http'), lambda r: r.fulfill(status=200, body='', content_type='text/css'))
    page = ctx.new_page()
    errs = []
    page.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    page.on('pageerror', lambda e: errs.append(str(e)))
    page.on('dialog', lambda d: (errs.append('dialog nativo: ' + d.message), d.dismiss()))
    page.goto(URL)
    page.wait_for_selector('.hero')  # que termine la primera carga antes de sembrar datos
    if seed is not None or theme:
        page.evaluate("""([seed, theme, P]) => new Promise(res => { localStorage.clear();
            if (seed) for (const [k, v] of Object.entries(seed)) localStorage.setItem(P + k, JSON.stringify(v));
            if (theme) localStorage.setItem(P + 'theme', theme);
            try { if (typeof store !== 'undefined' && store.idb) store.idb.close(); } catch (e) {}  // si no, el borrado queda bloqueado y la base vieja puede ganarle a la semilla
            const rq = indexedDB.deleteDatabase('control-mensual'); rq.onsuccess = rq.onerror = rq.onblocked = () => res(true); })""", [seed, theme, P])
        page.reload()
    page.wait_for_selector('.hero')
    return ctx, page, errs

def no_hscroll(page, w, label):
    sw = page.evaluate('document.documentElement.scrollWidth')
    check(sw == w, f'{label}: sin scroll horizontal (scrollWidth {sw} == {w})')

def flujo(b, w, h, theme):
    label = f'{w}x{h} {theme}'
    print(f'\n== Flujo {label}')
    ctx, page, errs = new_page(b, w, h, theme=theme, seed={})
    page.screenshot(path=str(SHOTS / f'resumen-{w}-{theme}.png'), full_page=True)
    no_hscroll(page, w, label)
    for tab in ['fijos', 'movimientos', 'historial', 'resumen']:
        page.click(f'.nav [data-tab={tab}]'); page.wait_for_timeout(150)
        no_hscroll(page, w, f'{label} pestaña {tab}')
    # tildar un pago
    page.click('.nav [data-tab=fijos]')
    before = page.locator('.row.is-done').count()
    page.locator('[data-act=toggle-gasto]').first.click(); page.wait_for_timeout(100)
    check(page.locator('.row.is-done').count() == before + 1, f'{label}: tildar pagado')
    # cargar movimiento
    page.click('.nav [data-tab=movimientos]')
    page.fill('#mov-form [name=desc]', 'Farmacia'); page.fill('#mov-form [name=monto]', '12.500')
    page.click('#mov-form button.btn')
    page.wait_for_timeout(150)
    check(page.locator('.row-title', has_text='Farmacia').count() == 1, f'{label}: cargar movimiento')
    movs = page.evaluate(f"JSON.parse(localStorage.getItem('{P}current')).movimientos")
    check(any(m['monto'] == 12500 for m in movs), f'{label}: movimiento guardado con monto 12500')
    # novedades desde el menú
    page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet')
    check(page.evaluate('VERSION') in page.locator('.ver-foot').inner_text(), f'{label}: versión visible en el menú')
    page.click('[data-run=novedades]'); page.wait_for_selector('.nov'); page.wait_for_timeout(500)
    page.screenshot(path=str(SHOTS / f'novedades-{w}-{theme}.png'))
    page.keyboard.press('Escape'); page.wait_for_timeout(100)
    # cerrar mes
    if w <= 720: page.click('#close-mobile')
    else: page.click('.appbar [data-act=cerrar-mes]')
    page.wait_for_selector('.sheet'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
    hist = page.evaluate(f"JSON.parse(localStorage.getItem('{P}history'))")
    check(len(hist) == 1, f'{label}: cerrar mes guarda en historial')
    page.click('.nav [data-tab=historial]'); page.wait_for_timeout(150)
    page.screenshot(path=str(SHOTS / f'historial-{w}-{theme}.png'), full_page=True)
    check(not errs, f'{label}: sin errores de consola {errs}')
    ctx.close()

def migracion(b):
    print('\n== Migración desde v1.0')
    ctx, page, errs = new_page(b, 390, 844, seed=V10)
    get = lambda k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    meta, cfg, cur, hist = get('meta'), get('config'), get('current'), get('history')
    check(meta and meta.get('schemaVersion', 0) >= 1, f'meta.schemaVersion grabado ({meta})')
    check(page.evaluate(f"!!localStorage.getItem('{P}pre-migracion-esquema-0')"), 'copia pre-migración guardada')
    check([g['id'] for g in cfg['gastos']] == ['g1', 'g2'], 'gastos conservados')
    check(cfg['gastos'][1].get('categoria') == 'hogar', 'categoría completada por migración (Expensas → hogar)')
    check(cur['mesLabel'] == 'Octubre 2026', 'mes actual conservado')
    check(cur['gastos']['g1'] == {'real': 61000, 'pagado': True}, 'monto real y pagado conservados')
    check(cur['ingresos']['i1']['cobrado'] is True, 'cobrado conservado')
    check(len(cur['movimientos']) == 1 and cur['movimientos'][0]['monto'] == 35000, 'movimientos conservados')
    check(len(hist) == 1 and hist[0]['ahorro'] == 200000, 'historial conservado')
    check(page.locator('.appbar .dot').count() == 1, 'aviso de novedades al actualizar')
    check('Octubre 2026' in page.inner_text('#mes-label'), 'la app muestra el mes migrado')
    # segunda apertura: no duplica ni rompe
    page.reload(); page.wait_for_selector('.hero')
    check(get('current') == cur, 'reabrir no cambia los datos')
    # abrir novedades apaga el aviso
    page.click('.appbar [data-act=menu]'); page.click('[data-run=novedades]'); page.wait_for_timeout(150)
    page.keyboard.press('Escape'); page.wait_for_timeout(100)
    check(page.locator('.appbar .dot').count() == 0, 'aviso de novedades se apaga al verlas')
    page.reload(); page.wait_for_selector('.hero')
    check(page.locator('.appbar .dot').count() == 0, 'aviso no vuelve tras recargar')
    # restaurar un respaldo v1.0 (sin schemaVersion)
    bk = pathlib.Path(SHOTS / 'respaldo-v10.json'); bk.write_text(json.dumps({'version': 2, **V10}), encoding='utf-8')
    page.set_input_files('#file-import', str(bk)); page.wait_for_timeout(300)
    check(get('config')['gastos'][1].get('categoria') == 'hogar', 'restaurar respaldo viejo lo migra')
    check(not errs, f'migración sin errores {errs}')
    ctx.close()

IDB_READ = """(k) => new Promise(res => { const rq = indexedDB.open('control-mensual');
  rq.onsuccess = () => { const db = rq.result; try { const g = db.transaction('kv').objectStore('kv').get(k);
    g.onsuccess = () => { db.close(); res(g.result ?? null); }; g.onerror = () => { db.close(); res(null); }; }
    catch (e) { db.close(); res(null); } }; rq.onerror = () => res(null); })"""
IDB_WRITE = """([k, v]) => new Promise(res => { const rq = indexedDB.open('control-mensual');
  rq.onsuccess = () => { const db = rq.result; const tx = db.transaction('kv', 'readwrite'); tx.objectStore('kv').put(v, k);
    tx.oncomplete = () => { db.close(); res(true); }; }; })"""

def doble_copia(b):
    print('\n== Doble copia IndexedDB + localStorage (v1.3)')
    # 1) Datos de la v1.2 (solo localStorage, esquema 1) pasan a IndexedDB sin pérdida
    V12 = json.loads(json.dumps(V10)); V12['meta'] = {'schemaVersion': 1, 'appVersion': '1.2', 'vistoNovedades': ['1.2']}
    V12['config']['gastos'][1]['categoria'] = 'hogar'
    ctx, page, errs = new_page(b, 390, 844, seed=V12)
    idb_cur = page.evaluate(IDB_READ, 'current')
    check(idb_cur and json.loads(idb_cur)['movimientos'][0]['monto'] == 35000, 'datos v1.2 copiados a IndexedDB')
    check(json.loads(page.evaluate(IDB_READ, 'history'))[0]['ahorro'] == 200000, 'historial copiado a IndexedDB')
    check(page.evaluate(IDB_READ, 'rev') == page.evaluate(f"localStorage.getItem('{P}rev')"), 'marca rev igual en las dos copias')
    page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet')
    check('Doble copia activa' in page.inner_text('.store-status'), 'menú muestra doble copia activa')
    page.screenshot(path=str(SHOTS / 'menu-doble-copia.png'))
    page.keyboard.press('Escape'); page.wait_for_timeout(100)
    # 2) Un cambio se escribe en las dos
    page.click('.nav [data-tab=movimientos]')
    page.fill('#mov-form [name=desc]', 'Verdulería'); page.fill('#mov-form [name=monto]', '4.321'); page.fill('#mov-form [name=fecha]', '2026-10-15')
    page.click('#mov-form button.btn'); page.wait_for_timeout(200)
    check(any(m['monto'] == 4321 for m in json.loads(page.evaluate(IDB_READ, 'current'))['movimientos']), 'movimiento nuevo también en IndexedDB')
    # 3) Se borra localStorage: al reabrir se recupera todo desde IndexedDB
    page.evaluate('localStorage.clear()'); page.reload(); page.wait_for_selector('.hero'); page.wait_for_timeout(200)
    cur = page.evaluate(f"JSON.parse(localStorage.getItem('{P}current'))")
    check(cur and len(cur['movimientos']) == 2 and cur['mesLabel'] == 'Octubre 2026', 'recuperación desde IndexedDB tras borrar localStorage')
    check('Recuperamos' in page.inner_text('#toast'), 'aviso de recuperación')
    check(page.evaluate(f"JSON.parse(localStorage.getItem('{P}history'))")[0]['ahorro'] == 200000, 'historial recuperado')
    # 4) Si IndexedDB tiene una versión más nueva (p. ej. localStorage lleno), gana IndexedDB
    newer = json.loads(page.evaluate(IDB_READ, 'current')); newer['mesLabel'] = 'Noviembre 2026'
    page.evaluate(IDB_WRITE, ['current', json.dumps(newer)])
    page.evaluate(IDB_WRITE, ['rev', str(10**13)])
    page.reload(); page.wait_for_selector('.hero'); page.wait_for_timeout(200)
    check('Noviembre 2026' in page.inner_text('#mes-label'), 'gana la copia más nueva (IndexedDB)')
    # 5) Empate o localStorage más nuevo: gana localStorage
    page.evaluate(f"""() => {{ const c = JSON.parse(localStorage.getItem('{P}current')); c.mesLabel = 'Diciembre 2026';
        localStorage.setItem('{P}current', JSON.stringify(c)); localStorage.setItem('{P}rev', String(2*10**13)); }}""")
    page.reload(); page.wait_for_selector('.hero'); page.wait_for_timeout(200)
    check('Diciembre 2026' in page.inner_text('#mes-label'), 'gana la copia más nueva (localStorage)')
    check(json.loads(page.evaluate(IDB_READ, 'current'))['mesLabel'] == 'Diciembre 2026', 'IndexedDB se resincroniza')
    check(not errs, f'doble copia sin errores {errs}')
    ctx.close()
    # 6) Navegador sin IndexedDB: sigue andando solo con localStorage
    ctx = b.new_context(viewport={'width': 390, 'height': 844})
    ctx.route(lambda u: u.startswith('http'), lambda r: r.fulfill(status=200, body='', content_type='text/css'))
    ctx.add_init_script("Object.defineProperty(window, 'indexedDB', {get(){ return undefined; }})")
    page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)))
    page.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    page.goto(URL); page.wait_for_selector('.hero')
    page.click('.nav [data-tab=fijos]'); page.locator('[data-act=toggle-gasto]').first.click(); page.wait_for_timeout(100)
    page.reload(); page.wait_for_selector('.hero'); page.click('.nav [data-tab=fijos]')
    check(page.locator('.row.is-done').count() >= 1, 'sin IndexedDB: guarda y recarga con localStorage')
    page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet')
    check('Copia única' in page.inner_text('.store-status'), 'sin IndexedDB: el menú lo indica')
    check(not errs, f'sin IndexedDB: sin errores {errs}')
    ctx.close()

def aviso_respaldo(b):
    print('\n== Aviso de respaldo (v1.4)')
    DIA = 864e5
    for w, h in [(390, 844), (1280, 900)]:
        for theme in ['light', 'dark']:
            label = f'{w} {theme}'
            ctx, page, errs = new_page(b, w, h, theme=theme, seed=V10)
            check(page.locator('#aviso-respaldo').count() == 1, f'{label}: aviso visible con datos y sin respaldo')
            check('Todavía no' in page.inner_text('#aviso-respaldo'), f'{label}: texto «todavía no descargaste»')
            no_hscroll(page, w, f'{label} con aviso')
            page.screenshot(path=str(SHOTS / f'aviso-respaldo-{w}-{theme}.png'))
            cur = page.evaluate(f"JSON.parse(localStorage.getItem('{P}current'))")
            check(cur['gastos']['g1'] == {'real': 61000, 'pagado': True}, f'{label}: datos conservados')
            if w == 390 and theme == 'light':
                with page.expect_download() as d:
                    page.click('[data-act=respaldo-ya]')
                check(d.value.suggested_filename.startswith('control-mensual-respaldo-'), 'descarga el respaldo desde el aviso')
                page.wait_for_timeout(200)
                check(page.locator('#aviso-respaldo').count() == 0, 'el aviso desaparece tras descargar')
                meta = page.evaluate(f"JSON.parse(localStorage.getItem('{P}meta'))")
                ult = meta['respaldo']['ultimo']
                check(isinstance(ult, (int, float)) and ult > 0, 'fecha del último respaldo guardada')
                page.reload(); page.wait_for_selector('.hero')
                check(page.locator('#aviso-respaldo').count() == 0, 'no vuelve al recargar')
                page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet')
                check('Último: hoy' in page.inner_text('[data-run=backup]'), 'menú muestra «Último: hoy»')
                page.keyboard.press('Escape')
                # simular último respaldo hace 9 días (en las dos copias)
                page.evaluate(SET_META_ULTIMO, [P, 9 * DIA])
                page.reload(); page.wait_for_selector('.hero')
                txt = page.inner_text('#aviso-respaldo') if page.locator('#aviso-respaldo').count() else ''
                check('Hace 9 días' in txt, f'a los 9 días vuelve: «Hace 9 días…» ({txt[:40]!r})')
                page.click('[data-act=respaldo-luego]'); page.wait_for_timeout(200)
                check(page.locator('#aviso-respaldo').count() == 0, '«Más tarde» oculta el aviso')
                meta = page.evaluate(f"JSON.parse(localStorage.getItem('{P}meta'))")
                pos = meta['respaldo'].get('pospuesto') or 0
                now = page.evaluate('Date.now()')
                check(2.9 * DIA < pos - now <= 3 * DIA + 1000, 'pospuesto 3 días')
                page.reload(); page.wait_for_selector('.hero')
                check(page.locator('#aviso-respaldo').count() == 0, 'sigue pospuesto al recargar')
            check(not errs, f'{label}: sin errores {errs}')
            ctx.close()

SET_META_ULTIMO = """([P, hace]) => new Promise(res => {
  const m = JSON.parse(localStorage.getItem(P + 'meta')); m.respaldo.ultimo = Date.now() - hace; const t = JSON.stringify(m);
  localStorage.setItem(P + 'meta', t);
  const rq = indexedDB.open('control-mensual');
  rq.onsuccess = () => { const db = rq.result; const tx = db.transaction('kv', 'readwrite'); tx.objectStore('kv').put(t, 'meta');
    tx.oncomplete = () => { db.close(); res(1); }; }; })"""

def respaldo_texto(b):
    print('\n== Respaldo como texto (v1.5)')
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    for w, h in [(390, 844), (1280, 900)]:
        for theme in ['light', 'dark']:
            label = f'{w} {theme}'
            ctx, page, errs = new_page(b, w, h, theme=theme, seed=V10)
            ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
            check(page.locator('[data-act=respaldo-copiar]').count() == 1, f'{label}: el aviso ofrece copiar como texto')
            page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet')
            check(page.locator('[data-run=copiar]').count() == 1 and page.locator('[data-run=pegar]').count() == 1, f'{label}: menú con Copiar y Pegar respaldo')
            page.screenshot(path=str(SHOTS / f'menu-texto-{w}-{theme}.png'))
            page.click('[data-run=copiar]'); page.wait_for_selector('.sheet textarea')
            no_hscroll(page, w, f'{label} hoja copiar')
            page.screenshot(path=str(SHOTS / f'copiar-{w}-{theme}.png'))
            page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
            clip = page.evaluate('navigator.clipboard.readText()')
            d = json.loads(clip)
            check(d['current']['gastos']['g1'] == {'real': 61000, 'pagado': True} and d['schemaVersion'] >= 1, f'{label}: portapapeles con el respaldo completo')
            check(page.locator('.sheet').count() == 0 and 'copiado' in page.inner_text('#toast'), f'{label}: hoja se cierra y avisa')
            meta = get(page, 'meta')
            check((meta['respaldo'].get('ultimo') or 0) > 0 and page.locator('#aviso-respaldo').count() == 0, f'{label}: copiar cuenta como respaldo y apaga el aviso')
            # pegar texto inválido: mensaje en línea y datos intactos
            antes = get(page, 'current')
            page.click('.appbar [data-act=menu]'); page.click('[data-run=pegar]'); page.wait_for_selector('.sheet textarea')
            page.fill('.sheet textarea', clip[:len(clip)//2]); page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
            check(page.locator('.sheet .form-err').count() == 1 and 'incompleto' in page.inner_text('.sheet .form-err'), f'{label}: texto cortado → «incompleto»')
            page.fill('.sheet textarea', 'hola, esto no es nada'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
            check('no parece un respaldo' in page.inner_text('.sheet .form-err'), f'{label}: texto ajeno → mensaje claro')
            page.fill('.sheet textarea', '{"config":{},"current":{},"schemaVersion":99}'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
            check('más nueva' in page.inner_text('.sheet .form-err'), f'{label}: esquema futuro rechazado')
            check(get(page, 'current') == antes, f'{label}: errores no tocan los datos')
            no_hscroll(page, w, f'{label} hoja pegar con error')
            page.screenshot(path=str(SHOTS / f'pegar-error-{w}-{theme}.png'))
            if w == 390 and theme == 'light':
                # «Pegar» desde el portapapeles llena el recuadro
                page.evaluate('navigator.clipboard.writeText("x")'); page.fill('.sheet textarea', '')
                page.evaluate(f'navigator.clipboard.writeText({json.dumps(clip)})')
                page.click('.sheet .actions button[type=button]'); page.wait_for_timeout(200)
                check(page.input_value('.sheet textarea') == clip, 'botón Pegar trae el portapapeles')
                page.keyboard.press('Escape'); page.wait_for_timeout(100)
                # cambiar datos y restaurar desde el texto (con texto alrededor, como en un mail)
                page.click('.nav [data-tab=movimientos]')
                page.fill('#mov-form [name=desc]', 'Kiosco'); page.fill('#mov-form [name=monto]', '999'); page.fill('#mov-form [name=fecha]', '2026-10-15')
                page.click('#mov-form button.btn'); page.wait_for_timeout(200)
                check(len(get(page, 'current')['movimientos']) == 2, 'cambio local antes de restaurar')
                page.click('.appbar [data-act=menu]'); page.click('[data-run=pegar]'); page.wait_for_selector('.sheet textarea')
                page.fill('.sheet textarea', 'Respaldo del martes:\n' + clip + '\n-- enviado desde mi celular')
                page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
                cur = get(page, 'current')
                check(len(cur['movimientos']) == 1 and cur['mesLabel'] == 'Octubre 2026', 'pegar restaura los datos copiados')
                pre = json.loads(page.evaluate(f"localStorage.getItem('{P}pre-restauracion')") or '{}')
                check(len(pre.get('current', {}).get('movimientos', [])) == 2, 'copia interna pre-restauración con lo anterior')
                check(json.loads(page.evaluate(IDB_READ, 'current'))['movimientos'] == cur['movimientos'], 'restauración escrita también en IndexedDB')
                # pegar un respaldo v1.0 (sin esquema) lo migra
                page.click('.appbar [data-act=menu]'); page.click('[data-run=pegar]'); page.wait_for_selector('.sheet textarea')
                page.fill('.sheet textarea', json.dumps({'version': 2, **V10})); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
                check(get(page, 'config')['gastos'][1].get('categoria') == 'hogar', 'pegar respaldo v1.0 lo migra')
                page.reload(); page.wait_for_selector('.hero')
                check(get(page, 'history')[0]['ahorro'] == 200000, 'datos restaurados persisten al recargar')
            else:
                page.keyboard.press('Escape')
            check(not errs, f'{label}: sin errores {errs}')
            ctx.close()
    # sin acceso al portapapeles: muestra cómo copiar a mano
    ctx, page, errs = new_page(b, 390, 844, seed=V10)
    page.evaluate("Object.defineProperty(navigator, 'clipboard', {get(){ return undefined; }}); document.execCommand = () => false;")
    page.click('.appbar [data-act=menu]'); page.click('[data-run=copiar]'); page.wait_for_selector('.sheet textarea')
    page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
    check(page.locator('.sheet .form-err').count() == 1 and 'Seleccionar todo' in page.inner_text('.sheet .form-err'), 'sin portapapeles: indica copiar a mano y no cierra')
    check(not (get(page, 'meta')['respaldo'].get('ultimo')), 'sin copiar no se anota respaldo')
    page.screenshot(path=str(SHOTS / 'copiar-sin-portapapeles.png'))
    check(not errs, f'sin portapapeles: sin errores {errs}')
    ctx.close()

def deshacer(b):
    print('\n== Deshacer al eliminar (v1.6)')
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'{w} {theme}'
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=V10)
        cur0, cfg0, hist0 = get(page, 'current'), get(page, 'config'), get(page, 'history')
        # movimiento
        page.click('.nav [data-tab=movimientos]'); page.wait_for_timeout(150)
        page.click('[data-act=del-mov][data-id=m1]'); page.wait_for_timeout(200)
        check(get(page, 'current')['movimientos'] == [], f'{label}: movimiento eliminado')
        check(page.locator('#toast.show #toast-undo').count() == 1, f'{label}: aviso con «Deshacer»')
        no_hscroll(page, w, label + ' con aviso')
        page.screenshot(path=str(SHOTS / f'deshacer-{w}-{theme}.png'))
        page.click('#toast-undo'); page.wait_for_timeout(250)
        check(get(page, 'current')['movimientos'] == cur0['movimientos'], f'{label}: movimiento recuperado igual')
        check(page.locator('.row-title', has_text='Súper').count() == 1, f'{label}: movimiento visible otra vez')
        check('recuperado' in page.inner_text('#toast') and page.locator('#toast-undo').count() == 0, f'{label}: confirma sin otro «Deshacer»')
        check(json.loads(page.evaluate(IDB_READ, 'current'))['movimientos'] == cur0['movimientos'], f'{label}: recuperado también en IndexedDB')
        # gasto fijo (el primero, pagado y con monto real)
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        page.click('.row-main[data-act=edit-gasto][data-id=g1]'); page.wait_for_selector('.sheet')
        page.click('.sheet .btn.danger'); page.wait_for_timeout(250)
        check([g['id'] for g in get(page, 'config')['gastos']] == ['g2'] and 'g1' not in get(page, 'current')['gastos'], f'{label}: gasto eliminado')
        page.click('#toast-undo'); page.wait_for_timeout(250)
        check(get(page, 'config')['gastos'] == cfg0['gastos'], f'{label}: gasto recuperado en su lugar')
        check(get(page, 'current')['gastos']['g1'] == cur0['gastos']['g1'], f'{label}: gasto conserva pagado y monto real')
        # ingreso (está en el Resumen)
        page.click('.nav [data-tab=resumen]'); page.wait_for_timeout(150)
        page.click('.row-main[data-act=edit-ingreso][data-id=i1]'); page.wait_for_selector('.sheet')
        page.click('.sheet .btn.danger'); page.wait_for_timeout(250)
        check(get(page, 'config')['ingresos'] == [], f'{label}: ingreso eliminado')
        page.click('#toast-undo'); page.wait_for_timeout(250)
        check(get(page, 'config')['ingresos'] == cfg0['ingresos'] and get(page, 'current')['ingresos'] == cur0['ingresos'], f'{label}: ingreso recuperado con cobrado')
        # mes del historial
        page.click('.nav [data-tab=historial]'); page.wait_for_timeout(150)
        page.click('[data-act=hist-toggle][data-i="0"]'); page.click('[data-act=hist-del][data-i="0"]'); page.wait_for_selector('.sheet')
        check('Deshacer' in page.inner_text('.sheet'), f'{label}: la hoja ya no dice «No se puede deshacer»')
        page.click('.sheet .btn.danger'); page.wait_for_timeout(250)
        check(get(page, 'history') == [], f'{label}: mes eliminado')
        page.click('#toast-undo'); page.wait_for_timeout(250)
        check(get(page, 'history') == hist0, f'{label}: mes recuperado')
        page.reload(); page.wait_for_selector('.hero')
        check(get(page, 'current') == cur0 and get(page, 'config') == cfg0 and get(page, 'history') == hist0, f'{label}: tras recargar, todo igual que al principio')
        # vence: pasado el tiempo el borrado queda firme
        page.click('.nav [data-tab=movimientos]'); page.wait_for_timeout(150)
        page.click('[data-act=del-mov][data-id=m1]'); page.wait_for_timeout(6500)
        check(page.locator('#toast.show').count() == 0 and get(page, 'current')['movimientos'] == [], f'{label}: a los 6 s el aviso se va y el borrado queda')
        check(page.evaluate("getComputedStyle(document.getElementById('toast')).pointerEvents") == 'none', f'{label}: aviso oculto no tapa toques')
        check(not errs, f'{label}: sin errores {errs}')
        ctx.close()

def validacion(b):
    print('\n== Validación en línea (v1.7)')
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    casos = {'12.500': 12500, '12.500,50': 12500.5, '1500.50': 1500.5, '1.250.000': 1250000, '$ 3.000': 3000,
             '1,5': 1.5, '': '', ',50': 0.5, '1,250,000': 1250000, '7.': 7}
    errores = ['-500', 'abc', '12,500', '1,234', '12.50.0', '1.2345', '5-3', '99999999999', '1,5,0', '12,345.6']
    ctx, page, errs = new_page(b, 390, 844, seed={})
    for t, v in casos.items():
        r = page.evaluate('t => leerMonto(t)', t)
        check(r.get('n') == v and 'error' not in r, f'leerMonto({t!r}) = {v!r} (dio {r})')
    for t in errores:
        r = page.evaluate('t => leerMonto(t)', t)
        check('error' in r, f'leerMonto({t!r}) da error ({r.get("error")})')
    check(page.evaluate("parseMonto('-500')") == '', 'parseMonto ignora negativos')
    ctx.close()
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'{w} {theme}'
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=V10)
        cfg0, cur0 = get(page, 'config'), get(page, 'current')
        # Gasto fijo nuevo con todo mal
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        page.click('[data-act=add-gasto]'); page.wait_for_selector('.sheet')
        page.fill('.sheet [name=vence]', '40'); page.fill('.sheet [name=estimado]', '-500'); page.fill('.sheet [name=real]', 'abc')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
        check(page.locator('.sheet').count() == 1, f'{label}: con errores la hoja queda abierta')
        for n in ['nombre', 'vence', 'estimado', 'real']:
            check(page.locator(f'.sheet [name={n}][aria-invalid=true]').count() == 1, f'{label}: error marcado en {n}')
        check(page.locator('.sheet .f-msg:not(.warn)').count() == 4, f'{label}: 4 mensajes en línea')
        check('negativo' in page.inner_text('.sheet'), f'{label}: dice que no puede ser negativo')
        check(get(page, 'config') == cfg0, f'{label}: nada guardado con errores')
        no_hscroll(page, w, label + ' hoja con errores')
        page.screenshot(path=str(SHOTS / f'validacion-gasto-{w}-{theme}.png'))
        page.fill('.sheet [name=nombre]', 'Internet'); page.wait_for_timeout(50)
        check(page.locator('.sheet [name=nombre][aria-invalid]').count() == 0 and page.locator('.sheet .f-msg').count() == 3, f'{label}: al escribir se limpia el error del campo')
        page.fill('.sheet [name=vence]', '15'); page.fill('.sheet [name=estimado]', '20.000'); page.fill('.sheet [name=real]', '250000')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
        check(page.locator('.sheet .f-msg.warn').count() == 1 and page.locator('.sheet button[type=submit]').inner_text() == 'Agregar igual', f'{label}: aviso de 10 veces el estimado con «Agregar igual»')
        check(len(get(page, 'config')['gastos']) == 2, f'{label}: el aviso no guarda todavía')
        page.screenshot(path=str(SHOTS / f'validacion-aviso-{w}-{theme}.png'))
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(250)
        cfg = get(page, 'config'); g = cfg['gastos'][-1]
        check(page.locator('.sheet').count() == 0 and g['nombre'] == 'Internet' and g['vence'] == 15 and g['estimado'] == 20000, f'{label}: «Guardar igual» guarda el gasto')
        check(get(page, 'current')['gastos'][g['id']]['real'] == 250000, f'{label}: monto real guardado')
        # Editar: cambiar el monto quita el aviso y vuelve el botón
        page.click(f'.row-main[data-act=edit-gasto][data-id="{g["id"]}"]'); page.wait_for_selector('.sheet')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(150)
        check(page.locator('.sheet .f-msg.warn').count() == 1, f'{label}: aviso al editar')
        page.fill('.sheet [name=real]', '21.000'); page.wait_for_timeout(50)
        check(page.locator('.sheet .f-msg').count() == 0 and page.locator('.sheet button[type=submit]').inner_text() == 'Guardar', f'{label}: al corregir se va el aviso')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
        check(page.locator('.sheet').count() == 0 and get(page, 'current')['gastos'][g['id']]['real'] == 21000, f'{label}: guarda directo sin aviso')
        # Ingreso sin nombre
        page.click('.nav [data-tab=resumen]'); page.wait_for_timeout(150)
        page.click('.row-main[data-act=edit-ingreso][data-id=i1]'); page.wait_for_selector('.sheet')
        page.fill('.sheet [name=nombre]', ''); page.fill('.sheet [name=estimado]', '1.2345')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(150)
        check(page.locator('.sheet [aria-invalid=true]').count() == 2, f'{label}: ingreso sin nombre y monto mal escrito')
        check(get(page, 'config')['ingresos'] == cfg0['ingresos'], f'{label}: ingreso sin cambios')
        page.keyboard.press('Escape'); page.wait_for_timeout(100)
        # Movimientos
        page.click('.nav [data-tab=movimientos]'); page.wait_for_timeout(150)
        page.click('#mov-form button.btn'); page.wait_for_timeout(150)
        check(page.locator('#mov-form [aria-invalid=true]').count() == 2, f'{label}: movimiento vacío marca descripción y monto')
        page.fill('#mov-form [name=desc]', 'Kiosco'); page.fill('#mov-form [name=monto]', '0')
        page.click('#mov-form button.btn'); page.wait_for_timeout(150)
        check('mayor a' in page.inner_text('#mov-form'), f'{label}: monto 0 no se acepta')
        page.fill('#mov-form [name=monto]', '12,500'); page.click('#mov-form button.btn'); page.wait_for_timeout(150)
        check('12.500' in page.inner_text('#mov-form'), f'{label}: sugiere 12.500 para «12,500»')
        no_hscroll(page, w, label + ' movimiento con error')
        page.screenshot(path=str(SHOTS / f'validacion-mov-{w}-{theme}.png'))
        check(len(get(page, 'current')['movimientos']) == 1, f'{label}: nada registrado con errores')
        # Fecha de otro mes (los datos son de Octubre 2026) + monto mayor a los ingresos
        page.fill('#mov-form [name=monto]', '2000000'); page.fill('#mov-form [name=fecha]', '2026-11-03')
        page.click('#mov-form button.btn'); page.wait_for_timeout(150)
        check(page.locator('#mov-form .f-msg.warn').count() == 2 and page.inner_text('#mov-form button.btn') == 'Agregar igual', f'{label}: avisos de fecha de otro mes y monto mayor a ingresos')
        page.screenshot(path=str(SHOTS / f'validacion-mov-aviso-{w}-{theme}.png'))
        page.click('#mov-form button.btn'); page.wait_for_timeout(200)
        movs = get(page, 'current')['movimientos']
        check(len(movs) == 2 and movs[-1]['monto'] == 2000000 and movs[-1]['fecha'] == '2026-11-03', f'{label}: «Agregar igual» registra')
        page.fill('#mov-form [name=desc]', 'Pan'); page.fill('#mov-form [name=monto]', '1500.50'); page.fill('#mov-form [name=fecha]', '2026-10-20')
        page.click('#mov-form button.btn'); page.wait_for_timeout(200)
        check(get(page, 'current')['movimientos'][-1]['monto'] == 1500.5, f'{label}: 1500.50 se registra directo como 1500,5')
        # Nombre del mes vacío
        page.evaluate('sheetRename()'); page.wait_for_selector('.sheet')
        page.fill('.sheet [name=mes]', ''); page.click('.sheet button[type=submit]'); page.wait_for_timeout(150)
        check(page.locator('.sheet [name=mes][aria-invalid=true]').count() == 1 and get(page, 'current')['mesLabel'] == 'Octubre 2026', f'{label}: nombre del mes vacío no se guarda')
        page.keyboard.press('Escape')
        check(json.loads(page.evaluate(IDB_READ, 'current'))['movimientos'] == get(page, 'current')['movimientos'], f'{label}: IndexedDB al día')
        check(not errs, f'{label}: sin errores {errs}')
        ctx.close()

AUDIT_JS = r"""() => {
  const cv=document.createElement('canvas'); cv.width=cv.height=1; const cx=cv.getContext('2d',{willReadFrequently:true});
  const rgba=s=>{ cx.clearRect(0,0,1,1); cx.fillStyle='#000'; cx.fillStyle=s; cx.fillRect(0,0,1,1); const d=cx.getImageData(0,0,1,1).data; return [d[0],d[1],d[2],d[3]/255]; };
  const over=(t,b)=>{ const a=t[3]; return [t[0]*a+b[0]*(1-a),t[1]*a+b[1]*(1-a),t[2]*a+b[2]*(1-a),1]; };
  const lum=c=>{ const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)}; return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2]); };
  const ratio=(a,b)=>{ const x=lum(a),y=lum(b); return (Math.max(x,y)+.05)/(Math.min(x,y)+.05); };
  const bgOf=el=>{ const layers=[]; let e=el;
    while(e && e.nodeType===1){ const cs=getComputedStyle(e);
      if(cs.backgroundImage && cs.backgroundImage!=='none' && /gradient/.test(cs.backgroundImage)){ // hero: usar el color más claro del degradado
        const cols=cs.backgroundImage.match(/(rgba?\([^)]*\)|color\([^)]*\)|#[0-9a-f]{3,8})/gi)||[]; let best=null;
        cols.forEach(c=>{ const v=rgba(c); if(!best||lum(v)>lum(best)) best=v; }); if(best){ layers.push([...best.slice(0,3),1]); break; } }
      const c=rgba(cs.backgroundColor); if(c[3]>0){ layers.push(c); if(c[3]>=1) break; }
      e=e.parentElement; }
    let base=[255,255,255,1]; if(!layers.length || layers[layers.length-1][3]<1){ base=rgba(getComputedStyle(document.body).backgroundColor); }
    for(let i=layers.length-1;i>=0;i--) base=over(layers[i],base); return base; };
  const out=[];
  const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
  const seen=new Set();
  while(walker.nextNode()){ const n=walker.currentNode; if(!n.textContent.trim()) continue; const el=n.parentElement; if(seen.has(el)) continue; seen.add(el);
    if(el.closest('svg')||el.closest('[aria-hidden=true]')) continue;
    const r=el.getBoundingClientRect(); if(!r.width||!r.height) continue;
    const cs=getComputedStyle(el); if(cs.visibility==='hidden') continue;
    let op=1; for(let e=el;e&&e.nodeType===1;e=e.parentElement) op*=Number(getComputedStyle(e).opacity);
    if(op<0.05) continue;
    const bg=bgOf(el); let fg=rgba(cs.color); fg=over([fg[0],fg[1],fg[2],fg[3]*op],bg);
    const size=parseFloat(cs.fontSize), bold=Number(cs.fontWeight)>=700;
    const large= size>=24 || (bold && size>=18.66);
    const need= large?3:4.5; const rr=ratio(fg,bg);
    if(rr<need) out.push({t:n.textContent.trim().slice(0,30), cls:el.className, r:Math.round(rr*100)/100, need});
  }
  return out;
}"""

A11Y_SEED = {
    'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 1000000, 'nota': ''}],
               'gastos': [{'id': 'g1', 'nombre': 'Luz', 'estimado': 50000, 'categoria': 'servicios', 'vence': 1, 'nota': 'n'},
                          {'id': 'g2', 'nombre': 'Nafta', 'estimado': 20000, 'categoria': 'transporte', 'vence': 21, 'nota': ''},
                          {'id': 'g3', 'nombre': 'Super', 'estimado': 20000, 'categoria': 'comida', 'vence': 5, 'nota': ''}]},
    'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'g1': {'real': 61000, 'pagado': True}, 'g2': {'real': '', 'pagado': False}, 'g3': {'real': '', 'pagado': False}},
                'ingresos': {'i1': {'real': '', 'cobrado': True}},
                'movimientos': [{'id': 'm1', 'desc': 'Kiosco', 'monto': 3500, 'categoria': 'ocio', 'fecha': '2026-11-05', 'ts': 1}]},
    'history': [{'mesLabel': 'Octubre 2026', 'ingresos': 900000, 'gastos': 700000, 'ahorro': 200000, 'guardado': '2026-10-01',
                 'detalle': {'porCat': {'servicios': 300000, 'comida': 400000}}}],
}

def foco(page):
    return page.evaluate("""() => { const a=document.activeElement; if(!a||a===document.body) return null;
        return {act:a.dataset?.act||null, id:a.dataset?.id||null, tag:a.tagName, inSheet:!!a.closest('.sheet'),
                outline:getComputedStyle(a).outlineStyle, ow:parseFloat(getComputedStyle(a).outlineWidth)} }""")

def tab_hasta(page, cond, maxn=60):
    for _ in range(maxn):
        page.keyboard.press('Tab'); f = foco(page)
        if f and cond(f): return f
    return None

def accesibilidad(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark'), (390, 844, 'dark'), (1280, 900, 'light')]:
        label = f'a11y {w} {theme}'
        print(f'\n== Accesibilidad (v1.8) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=A11Y_SEED)
        malos = set()
        for tab in ['resumen', 'fijos', 'movimientos', 'historial']:
            page.click(f'.nav [data-tab={tab}]'); page.wait_for_timeout(120)
            if tab == 'historial': page.click('.h-head'); page.wait_for_timeout(120)
            for o in page.evaluate(AUDIT_JS): malos.add(f"{o['t']} ({o['r']}<{o['need']})")
            sin_nombre = page.evaluate("""() => [...document.querySelectorAll('button,[role=button]')].filter(e=>e.offsetParent!==null)
                .filter(e=>!(e.getAttribute('aria-label')||e.textContent).trim()).map(e=>e.outerHTML.slice(0,60))""")
            check(not sin_nombre, f'{label} {tab}: todos los botones tienen nombre {sin_nombre}')
            sin_label = page.evaluate("""() => [...document.querySelectorAll('.inp')].filter(e=>!e.labels?.length && !e.getAttribute('aria-label')).map(e=>e.name)""")
            check(not sin_label, f'{label} {tab}: todos los campos tienen etiqueta {sin_label}')
        page.click('.appbar [data-act=menu]'); page.wait_for_timeout(250)
        for o in page.evaluate(AUDIT_JS): malos.add(f"{o['t']} ({o['r']}<{o['need']})")
        page.keyboard.press('Escape'); page.wait_for_timeout(100)
        check(not malos, f'{label}: contraste AA en todos los textos {sorted(malos)}')
        check(page.locator('.sheet').count() == 0, f'{label}: Escape cierra el menú')
        check((foco(page) or {}).get('act') == 'menu', f'{label}: el foco vuelve al botón de menú')

        # Teclado en Resumen: Tab hasta la fila de «Nafta», Enter abre la hoja de edición
        page.click('.nav [data-tab=resumen]'); page.wait_for_timeout(120)
        page.evaluate("document.activeElement.blur()")
        f = tab_hasta(page, lambda f: f['act'] == 'edit-gasto' and f['id'] == 'g2')
        check(f is not None, f'{label}: Tab llega a la fila de un gasto')
        check(f and f['outline'] != 'none' and f['ow'] >= 2, f'{label}: el foco se ve (contorno {f and f["outline"]})')
        page.screenshot(path=str(SHOTS / f'a11y-foco-{w}-{theme}.png'))
        page.keyboard.press('Enter'); page.wait_for_timeout(200)
        dlg = page.locator('.sheet[role=dialog][aria-modal=true]')
        check(dlg.count() == 1 and dlg.get_attribute('aria-labelledby') == 'sheet-title', f'{label}: Enter abre la hoja como diálogo con título')
        check((foco(page) or {}).get('inSheet'), f'{label}: el foco entra en la hoja')
        check(page.evaluate("document.getElementById('app').inert && document.querySelector('.appbar').inert"), f'{label}: el fondo queda inerte')
        dentro = True
        for _ in range(14):
            page.keyboard.press('Tab'); dentro = dentro and bool((foco(page) or {}).get('inSheet'))
        for _ in range(3):
            page.keyboard.press('Shift+Tab'); dentro = dentro and bool((foco(page) or {}).get('inSheet'))
        check(dentro, f'{label}: Tab y Shift+Tab no se escapan de la hoja')
        page.screenshot(path=str(SHOTS / f'a11y-hoja-{w}-{theme}.png'))
        page.keyboard.press('Escape'); page.wait_for_timeout(120)
        f = foco(page)
        check(page.locator('.sheet').count() == 0 and f and f['act'] == 'edit-gasto' and f['id'] == 'g2', f'{label}: Escape cierra y el foco vuelve a la fila {f}')
        check(not page.evaluate("document.getElementById('app').inert"), f'{label}: el fondo vuelve a estar activo')

        # Espacio en el check: tilda y el foco queda en el mismo gasto
        page.keyboard.press('Shift+Tab'); f = foco(page)
        check(f and f['act'] == 'toggle-gasto' and f['id'] == 'g2', f'{label}: Shift+Tab va al tilde del gasto')
        page.keyboard.press('Space'); page.wait_for_timeout(200)
        f = foco(page)
        check(get(page, 'current')['gastos']['g2']['pagado'] is True, f'{label}: Espacio tilda el pago')
        check(f and f['act'] == 'toggle-gasto' and f['id'] == 'g2', f'{label}: el foco sigue en el mismo tilde tras redibujar')
        check(page.get_attribute('[data-act=toggle-gasto][data-id=g2]', 'aria-pressed') == 'true', f'{label}: aria-pressed indica pagado')
        page.keyboard.press('Enter'); page.wait_for_timeout(200)
        check(get(page, 'current')['gastos']['g2']['pagado'] is False, f'{label}: Enter lo destilda')

        # Historial: Enter despliega el mes y aria-expanded lo indica
        page.click('.nav [data-tab=historial]'); page.wait_for_timeout(120)
        if page.get_attribute('.h-head', 'aria-expanded') == 'true': page.click('.h-head'); page.wait_for_timeout(120)
        check(page.get_attribute('.h-head', 'aria-expanded') == 'false', f'{label}: el mes arranca plegado')
        page.focus('.h-head'); page.keyboard.press('Enter'); page.wait_for_timeout(120)
        check(page.get_attribute('.h-head', 'aria-expanded') == 'true' and page.locator('.h-detail').count() == 1, f'{label}: Enter despliega el mes')
        check((foco(page) or {}).get('act') == 'hist-toggle', f'{label}: el foco queda en el mes')
        page.keyboard.press(' '); page.wait_for_timeout(120)
        check(page.get_attribute('.h-head', 'aria-expanded') == 'false', f'{label}: Espacio lo pliega')
        check(page.get_attribute('.nav [data-tab=historial]', 'aria-current') == 'page', f'{label}: la pestaña activa se anuncia')

        # Ctrl+Z deshace un borrado mientras se ve el aviso
        page.click('.nav [data-tab=movimientos]'); page.wait_for_timeout(120)
        page.focus('[data-act=del-mov][data-id=m1]'); page.keyboard.press('Enter'); page.wait_for_timeout(200)
        check(len(get(page, 'current')['movimientos']) == 0, f'{label}: se elimina el movimiento con el teclado')
        page.keyboard.press('Control+z'); page.wait_for_timeout(250)
        check([m['id'] for m in get(page, 'current')['movimientos']] == ['m1'], f'{label}: Ctrl+Z lo recupera')
        page.wait_for_timeout(2400)
        check(page.locator('#toast-undo').count() == 0, f'{label}: el «Deshacer» oculto no queda en el recorrido del teclado')

        # Etiquetas: tocar «Monto» enfoca su campo
        page.click('#mov-form label:has-text("Monto")')
        check(page.evaluate("document.activeElement.name") == 'monto', f'{label}: la etiqueta «Monto» enfoca su campo')
        no_hscroll(page, w, label)
        check(not errs, f'{label}: sin errores {errs}')
        ctx.close()

def redibujo(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    gs = [{'id': f'g{i}', 'nombre': f'Gasto {i}', 'estimado': 10000 + i, 'categoria': 'servicios', 'vence': (i % 28) + 1, 'nota': ''} for i in range(25)]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 1000000, 'nota': ''}], 'gastos': gs},
            'current': {'mesLabel': 'Octubre 2026', 'gastos': {x['id']: {'real': '', 'pagado': False} for x in gs},
                        'ingresos': {'i1': {'real': '', 'cobrado': False}},
                        'movimientos': [{'id': f'm{i}', 'desc': f'Compra {i}', 'monto': 1000 * i, 'categoria': 'comida', 'fecha': '2026-10-0' + str(i), 'ts': i} for i in range(1, 5)]},
            'history': []}
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark'), (390, 844, 'dark'), (1280, 900, 'light')]:
        label = f'redibujo {w} {theme}'
        print(f'\n== Redibujo fino (v1.9) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed)
        for tab in ['resumen', 'fijos']:
            page.click(f'.nav [data-tab={tab}]'); page.wait_for_timeout(500)
            sel = '[data-act=toggle-gasto][data-id=g12]'
            page.evaluate(f"document.querySelector('{sel}').scrollIntoView({{block:'center'}})"); page.wait_for_timeout(150)
            check(page.evaluate('scrollY') > 200, f'{label} {tab}: la prueba arranca con la página scrolleada')
            antes = page.evaluate(f"""() => {{ const b=document.querySelector('{sel}'); b.closest('.row').__marca=1;
                document.querySelector('.hero .bar i').__marca=1; return [scrollY, b.getBoundingClientRect().top]; }}""")
            page.click(sel); page.wait_for_timeout(250)
            despues = page.evaluate(f"""() => {{ const b=document.querySelector('{sel}');
                return [scrollY, b.getBoundingClientRect().top, !!b.closest('.row').__marca, !!document.querySelector('.hero .bar i').__marca,
                        b.closest('.row').classList.contains('is-done'), document.activeElement===b]; }}""")
            check(get(page, 'current')['gastos']['g12']['pagado'] is True, f'{label} {tab}: se tilda')
            check(despues[0] == antes[0] and abs(despues[1] - antes[1]) < 1, f'{label} {tab}: sin salto de scroll ({antes[:2]} → {despues[:2]})')
            check(despues[2] and despues[3], f'{label} {tab}: la fila y la barra son los mismos nodos')
            check(despues[4] and despues[5], f'{label} {tab}: la fila se ve pagada y el foco sigue en el tilde')
            page.click(sel); page.wait_for_timeout(200)
        page.screenshot(path=str(SHOTS / f'redibujo-{w}-{theme}.png'))
        # Ingresos
        page.click('.nav [data-tab=resumen]'); page.wait_for_timeout(200)
        page.evaluate("document.querySelector('[data-key=i-i1]').__marca=1")
        page.click('[data-act=toggle-ingreso][data-id=i1]'); page.wait_for_timeout(200)
        check(page.evaluate("!!document.querySelector('[data-key=i-i1]').__marca && document.querySelector('[data-key=i-i1]').classList.contains('is-done')"), f'{label}: cobrar un ingreso conserva la fila')
        # Filtro «Pendientes»: tildar quita solo esa fila
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        page.click('[data-act=filtro][data-f=pend]'); page.wait_for_timeout(150)
        page.evaluate("document.querySelector('[data-key=g-g6]').__marca=1")
        n0 = page.locator('#app .row').count()
        page.click('[data-act=toggle-gasto][data-id=g5]'); page.wait_for_timeout(200)
        check(page.locator('#app .row').count() == n0 - 1 and page.locator('[data-key=g-g5]').count() == 0, f'{label}: en «Pendientes» se va solo la fila tildada')
        check(page.evaluate("!!document.querySelector('[data-key=g-g6]').__marca"), f'{label}: las demás filas no se rehacen')
        page.click('[data-act=filtro][data-f=todos]'); page.wait_for_timeout(150)
        # Movimientos: borrar uno conserva los demás; lo escrito sobrevive; agregar vacía el formulario
        page.click('.nav [data-tab=movimientos]'); page.wait_for_timeout(200)
        page.evaluate("document.querySelector('[data-key=m-m1]').__marca=1; document.querySelector('[data-key=m-m4]').__marca=1")
        page.click('[data-act=del-mov][data-id=m2]'); page.wait_for_timeout(200)
        check(page.locator('[data-key=m-m2]').count() == 0 and page.evaluate("!!document.querySelector('[data-key=m-m1]').__marca && !!document.querySelector('[data-key=m-m4]').__marca"),
              f'{label}: borrar un movimiento conserva los nodos de los otros')
        page.fill('#mov-form [name=desc]', 'Farmacia'); page.fill('#mov-form [name=monto]', '4.200')
        page.evaluate("async () => { current.gastos.g1.pagado = true; await saveAll(); render(); }"); page.wait_for_timeout(150)
        check(page.input_value('#mov-form [name=desc]') == 'Farmacia' and page.input_value('#mov-form [name=monto]') == '4.200', f'{label}: lo escrito sobrevive a un redibujo')
        page.fill('#mov-form [name=fecha]', '2026-10-09'); page.click('#mov-form button.btn'); page.wait_for_timeout(250)
        movs = get(page, 'current')['movimientos']
        check(any(m['desc'] == 'Farmacia' and m['monto'] == 4200 for m in movs), f'{label}: el movimiento se registra')
        hoy = page.evaluate('todayISO()')
        check(page.input_value('#mov-form [name=desc]') == '' and page.input_value('#mov-form [name=monto]') == '' and page.input_value('#mov-form [name=fecha]') == hoy,
              f'{label}: al agregar, el formulario se vacía y la fecha vuelve a hoy')
        check(page.evaluate("document.activeElement.name") == 'desc', f'{label}: el foco vuelve a «Descripción»')
        # Pestañas siguen andando
        for tab in ['historial', 'fijos', 'resumen']:
            page.click(f'.nav [data-tab={tab}]'); page.wait_for_timeout(120)
            check(page.get_attribute(f'.nav [data-tab={tab}]', 'aria-current') == 'page', f'{label}: pestaña {tab}')
        check(page.locator('#app .row').count() == 26, f'{label}: Resumen completo tras cambiar de pestañas')
        no_hscroll(page, w, label)
        check(not errs, f'{label}: sin errores {errs}')
        ctx.close()

def calendario(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    import datetime
    hoy = datetime.date.today().replace(day=15)  # fecha fija a mitad de mes: el último día del mes chocaba con «31 cae en el último día»
    MES = ['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre']
    import calendar as pycal
    n = pycal.monthrange(hoy.year, hoy.month)[1]
    d_venc = 1 if hoy.day > 1 else None                 # día ya pasado (si hoy no es 1)
    d_fut = min(n, hoy.day + 10) if hoy.day + 10 <= n else None
    gs = [{'id': 'ga', 'nombre': 'Luz de prueba', 'estimado': 40000, 'categoria': 'servicios', 'vence': hoy.day, 'nota': ''},
          {'id': 'gb', 'nombre': 'Gas de prueba', 'estimado': 30000, 'categoria': 'servicios', 'vence': hoy.day, 'nota': ''},
          {'id': 'gc', 'nombre': 'Cuota de prueba', 'estimado': 90000, 'categoria': 'educacion', 'vence': 31, 'nota': ''},
          {'id': 'gd', 'nombre': 'Sin fecha de prueba', 'estimado': 15000, 'categoria': 'hogar', 'vence': '', 'nota': ''}]
    if d_venc: gs.append({'id': 'ge', 'nombre': 'Atrasado de prueba', 'estimado': 20000, 'categoria': 'hogar', 'vence': d_venc, 'nota': ''})
    est = {x['id']: {'real': '', 'pagado': False} for x in gs}; est['gb']['pagado'] = True
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs},
            'current': {'mesLabel': f'{MES[hoy.month-1]} {hoy.year}', 'gastos': est, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': []}
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark'), (390, 844, 'dark'), (1280, 900, 'light')]:
        label = f'calendario {w} {theme}'
        print(f'\n== Calendario del mes (v2.0) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=f'{hoy.isoformat()}T10:00:00')
        antes = get(page, 'config')
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        check(page.get_attribute('[data-act=vista][data-f=lista]', 'aria-pressed') == 'true' and page.locator('.cal').count() == 0, f'{label}: la lista es la vista por defecto')
        page.click('[data-act=vista][data-f=cal]'); page.wait_for_timeout(200)
        check(page.locator('.cal-d').count() == n, f'{label}: {n} días en la grilla')
        primero = page.evaluate("[...document.querySelector('.cal').children].findIndex(e=>e.classList.contains('cal-d'))")
        check(primero == datetime.date(hoy.year, hoy.month, 1).weekday(), f'{label}: la semana arranca en lunes (día 1 en columna {primero})')
        dh = f'.cal-d[data-i="{hoy.day}"]'
        check(page.get_attribute(dh, 'aria-pressed') == 'true' and 'hoy' in page.get_attribute(dh, 'class'), f'{label}: hoy está elegido y marcado')
        check(page.locator(f'{dh} .cal-dots i').count() == 2 and page.locator(f'{dh} .cal-dots i.ok').count() == 1 and page.locator(f'{dh} .cal-dots i.hoy').count() == 1,
              f'{label}: hoy tiene un punto pagado y uno «vence hoy»')
        check(page.inner_text(f'{dh} .cal-amt') == '$40k', f'{label}: el día muestra lo que falta pagar')
        check(page.locator('[data-key=g-ga]').count() == 1 and page.locator('[data-key=g-gb]').count() == 1, f'{label}: debajo se ven los gastos de hoy')
        check(page.locator(f'.cal-d[data-i="{n}"] .cal-dots i').count() == 1, f'{label}: el día 31 cae en el último día del mes ({n})')
        if d_venc and d_venc != hoy.day:
            check(page.locator(f'.cal-d[data-i="{d_venc}"] .cal-dots i.vencido').count() == 1 and 'e-vencido' in page.get_attribute(f'.cal-d[data-i="{d_venc}"]', 'class'), f'{label}: lo atrasado se ve vencido')
        lbl = page.get_attribute(dh, 'aria-label')
        check('Luz de prueba vence hoy' in lbl and 'Gas de prueba pagado' in lbl and 'hoy' in lbl, f'{label}: el día tiene nombre para lectores de pantalla ({lbl})')
        check(page.locator('.day-h', has_text='Sin día de vencimiento').count() == 1 and page.locator('[data-key=g-gd]').count() == 1, f'{label}: «Sin día de vencimiento» lista el gasto sin día')
        page.screenshot(path=str(SHOTS / f'calendario-{w}-{theme}.png'), full_page=True)
        # Tildar desde el calendario: mismo nodo, se guarda, el día pasa a pagado
        page.evaluate("document.querySelector('[data-key=g-ga]').__marca=1")
        page.click('[data-act=toggle-gasto][data-id=ga]'); page.wait_for_timeout(200)
        check(get(page, 'current')['gastos']['ga']['pagado'] is True, f'{label}: tildar desde el calendario guarda')
        check(page.evaluate("!!document.querySelector('[data-key=g-ga]').__marca"), f'{label}: la fila es el mismo nodo')
        check(page.inner_text(f'{dh} .cal-amt') == '✓' and page.locator(f'{dh} .cal-dots i.ok').count() == 2, f'{label}: el día queda como pagado')
        # Elegir otro día
        page.click(f'.cal-d[data-i="{n}"]'); page.wait_for_timeout(150)
        check(page.get_attribute(f'.cal-d[data-i="{n}"]', 'aria-pressed') == 'true' and page.locator('[data-key=g-gc]').count() == 1 and page.locator('[data-key=g-ga]').count() == 0,
              f'{label}: tocar el día {n} muestra su gasto')
        vacio = next(d for d in range(1, n + 1) if d not in (hoy.day, n, d_venc))
        page.click(f'.cal-d[data-i="{vacio}"]'); page.wait_for_timeout(150)
        check(page.locator('#app .empty', has_text='Nada vence este día').count() == 1, f'{label}: día sin vencimientos')
        # Teclado: flechas
        page.focus(f'.cal-d[data-i="{vacio}"]')
        page.keyboard.press('ArrowRight' if vacio < n else 'ArrowLeft'); page.wait_for_timeout(120)
        esp = vacio + 1 if vacio < n else vacio - 1
        check(page.evaluate('document.activeElement.dataset.i') == str(esp) and page.get_attribute(f'.cal-d[data-i="{esp}"]', 'aria-pressed') == 'true', f'{label}: la flecha mueve al día siguiente')
        if esp + 7 <= n:
            page.keyboard.press('ArrowDown'); page.wait_for_timeout(120)
            check(page.evaluate('document.activeElement.dataset.i') == str(esp + 7), f'{label}: flecha abajo salta una semana')
        # Editar desde el calendario abre la hoja
        page.click(f'.cal-d[data-i="{hoy.day}"]'); page.wait_for_timeout(120)
        page.click('[data-key=g-ga] .row-main'); page.wait_for_selector('.sheet')
        check(page.locator('.sheet [name=vence]').count() == 1, f'{label}: tocar el gasto abre su hoja')
        page.keyboard.press('Escape'); page.wait_for_timeout(150)
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en el calendario {[(o["t"], o["r"]) for o in malos]}')
        # Volver a la lista y pestañas
        page.click('[data-act=vista][data-f=lista]'); page.wait_for_timeout(150)
        check(page.locator('.cal').count() == 0 and page.locator('#app .row').count() == len(gs), f'{label}: vuelve a la lista')
        check(get(page, 'config') == antes, f'{label}: la configuración no cambia')
        no_hscroll(page, w, label)
        page.click('[data-act=vista][data-f=cal]'); page.wait_for_timeout(150); no_hscroll(page, w, label + ' (calendario)')
        check(not errs, f'{label}: sin errores {errs}')
        ctx.close()

def aviso_vence(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    def datos(mes, gs, pagados=()):
        est = {x['id']: {'real': '', 'pagado': x['id'] in pagados} for x in gs}
        return {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs},
                'current': {'mesLabel': mes, 'gastos': est, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []}, 'history': []}
    g = lambda i, n, m, v: {'id': i, 'nombre': n, 'estimado': m, 'categoria': 'servicios', 'vence': v, 'nota': ''}
    gs = [g('gx', 'Lejano de prueba', 10000, 25), g('gc', 'Cuota de prueba', 30000, 17), g('gb', 'Luz de prueba', 20000, 15),
          g('ga', 'Atrasado de prueba', 11000, 10), g('gd', 'Pagado de prueba', 50000, 16), g('gf', 'Sin día de prueba', 9000, '')]
    seed = datos('Noviembre 2026', gs, pagados=('gd',))
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark'), (390, 844, 'dark'), (1280, 900, 'light')]:
        label = f'aviso vence {w} {theme}'
        print(f'\n== Aviso de vencimientos (v2.1) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha='2026-11-15T10:00:00')
        antes = get(page, 'config')
        av = page.locator('#aviso-vence')
        check(av.count() == 1, f'{label}: aparece el aviso en Resumen')
        check(page.evaluate("document.querySelector('#aviso-vence').previousElementSibling.matches('.nav')"), f'{label}: está arriba de todo (debajo de las pestañas)')
        check(av.locator('b').first.inner_text() == 'Atrasado de prueba está vencido', f'{label}: título por lo vencido')
        txt = av.inner_text().replace('\xa0', ' ')
        check('1 vence hoy y 1 vence en los próximos días' in txt and '$ 61.000' in txt, f'{label}: resumen y total ({txt[:120]!r})')
        orden = page.evaluate("[...document.querySelectorAll('#aviso-vence .va-row')].map(e=>e.dataset.key)")
        check(orden == ['va-ga', 'va-gb', 'va-gc'], f'{label}: vencido, hoy y en 2 días, sin pagados, lejanos ni sin día ({orden})')
        tags = page.evaluate("[...document.querySelectorAll('#aviso-vence .va-row .tag')].map(e=>e.textContent)")
        check(tags == ['Vencido · día 10', 'Vence hoy', 'Vence en 2 días'], f'{label}: etiquetas ({tags})')
        check('danger' in av.get_attribute('class'), f'{label}: con algo vencido el aviso es rojo')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA con el aviso {[(o["t"], o["r"]) for o in malos]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'aviso-vence-{w}-{theme}.png'))
        # Pagar desde el aviso y deshacer
        page.click('[data-act=aviso-pagar][data-id=ga]'); page.wait_for_timeout(200)
        check(get(page, 'current')['gastos']['ga']['pagado'] is True, f'{label}: «Pagado» desde el aviso guarda')
        check(page.locator('[data-key=va-ga]').count() == 0 and av.locator('b').first.inner_text() == 'Hoy vence Luz de prueba', f'{label}: sale del aviso y cambia el título')
        check('danger' not in av.get_attribute('class'), f'{label}: sin vencidos el aviso es ámbar')
        check(page.get_attribute('[data-act=toggle-gasto][data-id=ga]', 'aria-pressed') == 'true', f'{label}: la fila del checklist también queda tildada')
        page.click('#toast-undo'); page.wait_for_timeout(200)
        check(get(page, 'current')['gastos']['ga']['pagado'] is False and page.locator('[data-key=va-ga]').count() == 1, f'{label}: «Deshacer» lo devuelve')
        # Ver en el calendario
        page.click('#aviso-vence [data-act=ver-cal]'); page.wait_for_timeout(200)
        check(page.locator('.nav [data-tab=fijos]').get_attribute('aria-current') == 'page' and page.locator('.cal').count() == 1, f'{label}: «Ver en el calendario» abre el calendario')
        check(page.get_attribute('.cal-d[data-i="15"]', 'aria-pressed') == 'true', f'{label}: con el día de hoy elegido')
        check(get(page, 'config') == antes, f'{label}: la configuración no cambia')
        check(not errs, f'{label}: sin errores {errs}')
        ctx.close()
    print('\n== Aviso de vencimientos: otros casos')
    # Otro mes: sin aviso
    ctx, page, errs = new_page(b, 390, 844, seed=datos('Octubre 2026', gs), fecha='2026-11-15T10:00:00')
    check(page.locator('#aviso-vence').count() == 0, 'mes que no es el actual: sin aviso')
    check(not errs, f'sin errores {errs}'); ctx.close()
    # Solo próximos, uno solo
    ctx, page, errs = new_page(b, 390, 844, seed=datos('Noviembre 2026', [g('gc', 'Cuota de prueba', 30000, 17), g('gx', 'Lejano de prueba', 10000, 25)]), fecha='2026-11-15T10:00:00')
    check(page.inner_text('#aviso-vence b') == 'Cuota de prueba: vence en 2 días', 'uno solo en 2 días: título «vence en 2 días»')
    page.click('[data-act=aviso-pagar][data-id=gc]'); page.wait_for_timeout(200)
    check(page.locator('#aviso-vence').count() == 0, 'pagado lo único: el aviso desaparece')
    check(not errs, f'sin errores {errs}'); ctx.close()
    # Mañana
    ctx, page, errs = new_page(b, 390, 844, seed=datos('Noviembre 2026', [g('gc', 'Cuota de prueba', 30000, 16)]), fecha='2026-11-15T10:00:00')
    check(page.inner_text('#aviso-vence b') == 'Cuota de prueba: vence mañana', 'vence mañana')
    ctx.close()
    # Día 31 en un mes de 30: vence hoy el 30
    ctx, page, errs = new_page(b, 1280, 900, seed=datos('Noviembre 2026', [g('gc', 'Cuota de prueba', 30000, 31), g('gy', 'Agua de prueba', 30000, 30)]), fecha='2026-11-30T10:00:00')
    check(page.inner_text('#aviso-vence b') == 'Hoy vencen 2 gastos', 'día 31 en un mes de 30 vence hoy (30)')
    check(page.locator('[data-key=g-gc] .tag', has_text='Vence hoy').count() == 1, 'la etiqueta de la fila también dice «Vence hoy»')
    check(not errs, f'sin errores {errs}'); ctx.close()
    # Todo pagado o sin gastos: sin aviso
    ctx, page, errs = new_page(b, 390, 844, seed=datos('Noviembre 2026', [g('gc', 'Cuota de prueba', 30000, 10)], pagados=('gc',)), fecha='2026-11-15T10:00:00')
    check(page.locator('#aviso-vence').count() == 0, 'todo pagado: sin aviso'); ctx.close()

def ics(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    g = lambda i, n, m, v, c='servicios', nota='': {'id': i, 'nombre': n, 'estimado': m, 'categoria': c, 'vence': v, 'nota': nota}
    gs = [g('ga', 'Luz de prueba', 20000, 15), g('gb', 'Colegio, cuota; prueba', 90000, 31, 'educacion', 'Nota larga de prueba con acentos: año, cañería, música y más texto para pasar los 75 octetos de una línea'),
          g('gc', 'Pagado de prueba', 50000, 5), g('gd', 'Sin día de prueba', 9000, '')]
    est = {x['id']: {'real': '', 'pagado': x['id'] == 'gc'} for x in gs}; est['ga']['real'] = 23500
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': est, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []}, 'history': []}
    def bajar(page):
        with page.expect_download() as dl:
            page.click('.sheet .actions button[type=submit]')
        d = dl.value; raw = open(d.path(), 'rb').read()
        return d.suggested_filename, raw
    def eventos(txt):
        un = txt.replace('\r\n ', '')
        return [e.split('END:VEVENT')[0] for e in un.split('BEGIN:VEVENT')[1:]]
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'ics {w} {theme}'
        print(f'\n== Agregar al calendario (v2.2) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha='2026-11-10T10:00:00')
        antes = (get(page, 'config'), get(page, 'current'))
        page.click('.nav [data-tab=fijos]'); page.click('[data-act=vista][data-f=cal]'); page.wait_for_timeout(150)
        check(page.locator('#app [data-act=ics]').count() == 1, f'{label}: botón «Agregar al calendario» en el calendario')
        no_hscroll(page, w, label + ' calendario')
        page.screenshot(path=str(SHOTS / f'ics-cal-{w}-{theme}.png'))
        page.click('#app [data-act=ics]'); page.wait_for_selector('.sheet'); page.wait_for_timeout(450)
        check(page.inner_text('#sheet-title') == 'Agregar al calendario', f'{label}: se abre la hoja')
        check('Noviembre 2026' in page.inner_text('.sheet .sheet-note') and 'undefined' not in page.inner_text('.sheet'), f'{label}: la hoja nombra el mes')
        check(page.input_value('.sheet [name=alarma]') == '1d' and page.input_value('.sheet [name=todos]') == '0', f'{label}: por defecto 1 día antes y solo sin pagar')
        check(page.locator('.ics-row').count() == 2 and 'Falta pagar $' in page.inner_text('.ics-h'), f'{label}: vista previa con 2 sin pagar')
        page.screenshot(path=str(SHOTS / f'ics-hoja-{w}-{theme}.png'))
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja {[(o["t"], o["r"]) for o in malos]}')
        page.select_option('.sheet [name=todos]', '1'); page.wait_for_timeout(80)
        check(page.locator('.ics-row').count() == 3 and page.locator('.ics-row.pagado').count() == 1, f'{label}: «Todos» suma el pagado en la vista previa')
        page.select_option('.sheet [name=todos]', '0'); page.wait_for_timeout(80)
        nombre, raw = bajar(page)
        txt = raw.decode('utf-8')
        check(nombre == 'vencimientos-2026-11.ics', f'{label}: nombre del archivo ({nombre})')
        check(txt.startswith('BEGIN:VCALENDAR\r\n') and txt.endswith('END:VCALENDAR\r\n') and '\n' not in txt.replace('\r\n', ''), f'{label}: formato con CRLF')
        check(max(len(l.encode()) for l in txt.split('\r\n')) <= 75, f'{label}: ninguna línea pasa los 75 octetos')
        ev = eventos(txt)
        check(len(ev) == 2, f'{label}: 2 eventos (sin el pagado ni el que no tiene día)')
        luz = next((e for e in ev if 'Luz de prueba' in e), ''); col = next((e for e in ev if 'Colegio' in e), '')
        check('DTSTART;VALUE=DATE:20261115' in luz and 'DTEND;VALUE=DATE:20261116' in luz, f'{label}: Luz el 15, todo el día')
        check('DTSTART;VALUE=DATE:20261130' in col and 'DTEND;VALUE=DATE:20261201' in col, f'{label}: el 31 cae el 30 de noviembre')
        check('UID:cm-ga-202611@control-mensual' in luz, f'{label}: UID estable por gasto y mes')
        check('23.500' in luz and 'TRIGGER:-PT15H' in luz and luz.count('BEGIN:VALARM') == 1, f'{label}: monto real y aviso 1 día antes a las 9')
        check(r'Colegio\, cuota\; prueba' in col and 'Nota: Nota larga' in col and '(estimado)' in col, f'{label}: texto escapado, nota y «estimado»')
        check(get(page, 'meta').get('ics') == {'alarma': '1d', 'todos': False}, f'{label}: preferencia guardada')
        page.wait_for_timeout(100)
        check('Descargado: 2 vencimientos' in page.inner_text('#toast'), f'{label}: aviso de descarga')
        # Desde el menú: sin aviso + todos
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet')
        page.click('.sheet [data-run=ics]'); page.wait_for_selector('.sheet [name=alarma]')
        page.select_option('.sheet [name=alarma]', 'no'); page.select_option('.sheet [name=todos]', '1')
        _, raw2 = bajar(page); ev2 = eventos(raw2.decode('utf-8'))
        check(len(ev2) == 3 and not any('VALARM' in e for e in ev2) and any('✓ Vence Pagado de prueba' in e for e in ev2), f'{label}: «Sin aviso» y «Todos» (pagado con ✓)')
        page.reload(); page.wait_for_selector('.hero')
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet'); page.click('.sheet [data-run=ics]'); page.wait_for_selector('.sheet [name=alarma]')
        check(page.input_value('.sheet [name=alarma]') == 'no' and page.input_value('.sheet [name=todos]') == '1', f'{label}: recuerda la elección al recargar')
        page.select_option('.sheet [name=alarma]', '7d'); page.select_option('.sheet [name=todos]', '0')
        _, raw3 = bajar(page); ev3 = eventos(raw3.decode('utf-8'))
        check(len(ev3) == 2 and all('TRIGGER:-P6DT15H' in e for e in ev3), f'{label}: aviso 1 semana antes')
        check((get(page, 'config'), get(page, 'current')) == antes, f'{label}: los datos no cambian')
        no_hscroll(page, w, label)
        check(not errs, f'{label}: sin errores {errs}')
        ctx.close()
    print('\n== Agregar al calendario: todo pagado')
    s2 = json.loads(json.dumps(seed)); 
    for k in s2['current']['gastos']: s2['current']['gastos'][k]['pagado'] = True
    ctx, page, errs = new_page(b, 390, 844, seed=s2, fecha='2026-11-10T10:00:00')
    page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet'); page.click('.sheet [data-run=ics]'); page.wait_for_selector('.sheet [name=alarma]')
    check('No queda nada por pagar' in page.inner_text('.ics-prev'), 'todo pagado: mensaje en la vista previa')
    descargas = []; page.on('download', lambda d: descargas.append(d))
    page.click('.sheet .actions button[type=submit]'); page.wait_for_timeout(300)
    check(not descargas and page.locator('.sheet').count() == 1, 'todo pagado: no descarga y la hoja sigue abierta')
    check(not errs, f'sin errores {errs}')
    ctx.close()

def gcal(b):
    from urllib.parse import urlparse, parse_qs
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    g = lambda i, n, m, v, c='servicios', nota='': {'id': i, 'nombre': n, 'estimado': m, 'categoria': c, 'vence': v, 'nota': nota}
    gs = [g('ga', 'Luz de prueba', 20000, 15, nota='Cliente de prueba 123'), g('gb', 'Colegio & cuota', 90000, 31, 'educacion'), g('gd', 'Sin día de prueba', 9000, '')]
    est = {x['id']: {'real': '', 'pagado': False} for x in gs}; est['ga']['real'] = 23500
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': est, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []}, 'history': []}
    def q(page):
        u = urlparse(page.get_attribute('.sheet .btn-gcal', 'href') or '')
        return u, {k: v[0] for k, v in parse_qs(u.query).items()}
    def abrir(page, id):
        page.click(f'.row-main[data-act=edit-gasto][data-id={id}]'); page.wait_for_selector('.sheet #gcal'); page.wait_for_timeout(400)
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'gcal {w} {theme}'
        print(f'\n== Agregar a Google Calendar (v2.3) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha='2026-11-10T10:00:00')
        antes = (get(page, 'config'), get(page, 'current'))
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        abrir(page, 'ga')
        a = page.locator('.sheet .btn-gcal')
        check(a.is_visible() and 'Agregar a Google Calendar' in a.inner_text(), f'{label}: botón visible en la hoja del gasto')
        check(a.get_attribute('target') == '_blank' and 'noopener' in (a.get_attribute('rel') or ''), f'{label}: abre en pestaña nueva (noopener)')
        u, p = q(page)
        check(u.scheme == 'https' and u.netloc == 'calendar.google.com' and u.path == '/calendar/render' and p.get('action') == 'TEMPLATE', f'{label}: enlace de Google Calendar ({u.geturl()[:60]})')
        check(p.get('dates') == '20261115/20261116', f'{label}: día 15, todo el día ({p.get("dates")})')
        check(p.get('text', '').replace('\xa0', ' ') == 'Vence Luz de prueba · $ 23.500', f'{label}: título con monto real ({p.get("text")!r})')
        det = p.get('details', '')
        check('Categoría: ' in det and 'Estado: sin pagar' in det and 'Nota: Cliente de prueba 123' in det and '(estimado)' not in det, f'{label}: detalles ({det!r})')
        check('15 de noviembre 2026' in page.inner_text('#gcal p'), f'{label}: indica la fecha')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja {[(o["t"], o["r"]) for o in malos]}')
        no_hscroll(page, w, label + ' hoja')
        page.locator('.sheet #gcal').scroll_into_view_if_needed()
        page.screenshot(path=str(SHOTS / f'gcal-{w}-{theme}.png'))
        # Usa lo escrito sin guardar
        page.fill('.sheet [name=vence]', '31'); page.fill('.sheet [name=real]', ''); page.fill('.sheet [name=nota]', 'Otra nota')
        u, p = q(page)
        check(p.get('dates') == '20261130/20261201', f'{label}: 31 cae el 30 de noviembre ({p.get("dates")})')
        check(p.get('text', '').replace('\xa0', ' ') == 'Vence Luz de prueba · $ 20.000' and '(estimado)' in p.get('details', '') and 'Otra nota' in p.get('details', ''), f'{label}: usa estimado y nota escritos')
        page.fill('.sheet [name=vence]', '')
        check(not a.is_visible() and 'Poné el día de vencimiento' in page.inner_text('#gcal p'), f'{label}: sin día, el botón se oculta y lo indica')
        page.fill('.sheet [name=vence]', '15')
        if w == 1280:
            with ctx.expect_page() as np:
                a.click()
            nueva = np.value
            check(nueva.url.startswith('https://calendar.google.com/calendar/render?action=TEMPLATE'), f'{label}: al tocar abre Google Calendar en otra pestaña')
            nueva.close()
        page.keyboard.press('Escape'); page.wait_for_timeout(200)
        check((get(page, 'config'), get(page, 'current')) == antes, f'{label}: los datos no cambian si no se guarda')
        abrir(page, 'gd')
        check(not page.locator('.sheet .btn-gcal').is_visible(), f'{label}: gasto sin día: sin botón')
        page.keyboard.press('Escape'); page.wait_for_timeout(200)
        abrir(page, 'gb'); u, p = q(page)
        check(p.get('text') and '&' in p['text'] and p.get('dates') == '20261130/20261201', f'{label}: caracteres especiales y 31→30')
        page.keyboard.press('Escape'); page.wait_for_timeout(200)
        # Gasto nuevo
        page.click('[data-act=add-gasto]') if page.locator('[data-act=add-gasto]').count() else None
        if page.locator('.sheet #gcal').count():
            page.wait_for_timeout(400)
            check(not page.locator('.sheet .btn-gcal').is_visible(), f'{label}: gasto nuevo sin día: sin botón')
            page.fill('.sheet [name=nombre]', 'Nuevo de prueba'); page.fill('.sheet [name=vence]', '3'); page.fill('.sheet [name=estimado]', '1.000')
            u, p = q(page)
            check(p.get('dates') == '20261103/20261104' and 'Nuevo de prueba' in p.get('text', ''), f'{label}: gasto nuevo con día genera enlace')
            page.keyboard.press('Escape'); page.wait_for_timeout(200)
        else:
            check(False, f'{label}: no encontré el botón para agregar gasto')
        check(not errs, f'{label}: sin errores {errs}')
        ctx.close()

# Notification simulada: estado en window.name (sobrevive a recargas y no toca el almacenamiento): 'perm', 'resp' y 'notifs'.
NOTIF_MOCK = """(() => { if (%s) { delete window.Notification; return; }
  const st = () => { try { return JSON.parse(window.name || '{}'); } catch (e) { return {}; } };
  const ss = {getItem: k => st()[k] ?? null, setItem: (k, v) => { const o = st(); o[k] = v; window.name = JSON.stringify(o); }}; if (!ss.getItem('perm')) ss.setItem('perm', '%s');
  class N { constructor(t, o) { const l = JSON.parse(ss.getItem('notifs') || '[]'); l.push({t, body: o && o.body, tag: o && o.tag}); ss.setItem('notifs', JSON.stringify(l)); this.onclick = null; window.__ultima = this; }
    close() {} static get permission() { return ss.getItem('perm'); }
    static requestPermission() { const r = ss.getItem('resp') || 'granted'; ss.setItem('perm', r); return Promise.resolve(r); } }
  window.Notification = N; })();"""

def notif(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    notifs = lambda page: page.evaluate("JSON.parse(JSON.parse(window.name||'{}').notifs||'[]')")
    g = lambda i, n, m, v: {'id': i, 'nombre': n, 'estimado': m, 'categoria': 'servicios', 'vence': v, 'nota': ''}
    gs = [g('ga', 'Atrasado de prueba', 11000, 10), g('gb', 'Luz de prueba', 20000, 15), g('gx', 'Lejano de prueba', 10000, 25)]
    def datos(mes='Noviembre 2026', meta=None):
        d = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs},
             'current': {'mesLabel': mes, 'gastos': {x['id']: {'real': '', 'pagado': False} for x in gs}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
             'history': []}
        if meta is not None: d['meta'] = {'schemaVersion': 1, 'appVersion': '2.4', 'vistoNovedades': ['2.4'], 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}, **meta}
        return d
    F = '2026-11-15T10:00:00'
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark'), (390, 844, 'dark'), (1280, 900, 'light')]:
        label = f'notif {w} {theme}'
        print(f'\n== Avisos del navegador (v2.4) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=datos(), fecha=F, init=NOTIF_MOCK % ('false', 'default'))
        page.evaluate("(() => { const o = JSON.parse(window.name||'{}'); delete o.notifs; window.name = JSON.stringify(o); })()")
        antes = (get(page, 'config'), get(page, 'current'))
        link = page.locator('#aviso-vence [data-act=notif]')
        check(link.count() == 1 and link.inner_text() == 'Avisarme con una notificación', f'{label}: enlace en el aviso de vencimientos')
        check(notifs(page) == [], f'{label}: sin activar no se notifica')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'notif-aviso-{w}-{theme}.png'))
        link.click(); page.wait_for_selector('.sheet .notif-estado'); page.wait_for_timeout(400)
        check('Desactivados' in page.inner_text('.notif-estado'), f'{label}: la hoja dice que están desactivados')
        check('Atrasado de prueba está vencido' in page.inner_text('.sheet'), f'{label}: cuenta lo de hoy')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja {[(o["t"], o["r"]) for o in malos]}')
        no_hscroll(page, w, label + ' hoja')
        page.screenshot(path=str(SHOTS / f'notif-hoja-{w}-{theme}.png'))
        page.click('.sheet .actions button:has-text("Activar avisos")'); page.wait_for_timeout(400)
        n = notifs(page)
        check(len(n) == 1 and n[0]['t'] == 'Atrasado de prueba está vencido', f'{label}: al activar llega la notificación ({n})')
        body = (n[0]['body'] if n else '').replace('\xa0', ' ')
        check('Atrasado de prueba · Vencido · día 10' in body and 'Luz de prueba · Vence hoy' in body and 'Total a pagar: $ 31.000' in body and 'Lejano' not in body, f'{label}: cuerpo con filas y total ({body!r})')
        m = get(page, 'meta')
        check(m.get('notif') == {'activo': True, 'ultimo': '2026-11-15'}, f'{label}: meta.notif guardado ({m.get("notif")})')
        check(page.locator('.sheet').count() == 0 and page.locator('#aviso-vence [data-act=notif]').count() == 0, f'{label}: se cierra la hoja y el enlace desaparece')
        check('Avisos activados' in page.inner_text('#toast'), f'{label}: aviso «Avisos activados»')
        page.evaluate("window.__ultima.onclick && window.__ultima.onclick()")
        check(page.locator('.nav [data-tab=resumen]').get_attribute('aria-current') == 'page', f'{label}: tocar la notificación lleva al Resumen')
        page.reload(); page.wait_for_selector('.hero'); page.wait_for_timeout(300)
        check(len(notifs(page)) == 1, f'{label}: al recargar el mismo día no repite')
        page.evaluate("ui.notif.ultimo='2026-11-14'; document.dispatchEvent(new Event('visibilitychange'))"); page.wait_for_timeout(300)
        check(len(notifs(page)) == 2, f'{label}: al volver a la app otro día avisa de nuevo')
        # Menú y hoja activa
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet .menu-item[data-run=notif]')
        check('Activas' in page.inner_text('.menu-item[data-run=notif]'), f'{label}: el menú muestra el estado')
        page.click('.menu-item[data-run=notif]'); page.wait_for_selector('.sheet .notif-estado.on'); page.wait_for_timeout(400)
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja activa {[(o["t"], o["r"]) for o in malos]}')
        page.screenshot(path=str(SHOTS / f'notif-activa-{w}-{theme}.png'))
        page.click('.sheet .actions button:has-text("Probar")'); page.wait_for_timeout(300)
        check(len(notifs(page)) == 3 and page.locator('.sheet').count() == 1, f'{label}: «Probar» muestra una y deja la hoja abierta')
        page.click('.sheet .actions button:has-text("Desactivar")'); page.wait_for_timeout(300)
        check(get(page, 'meta')['notif']['activo'] is False and page.locator('#aviso-vence [data-act=notif]').count() == 1, f'{label}: «Desactivar» guarda y vuelve el enlace')
        page.evaluate("ui.notif.ultimo=null; document.dispatchEvent(new Event('visibilitychange'))"); page.wait_for_timeout(300)
        check(len(notifs(page)) == 3, f'{label}: desactivados no avisa')
        check((get(page, 'config'), get(page, 'current')) == antes, f'{label}: los datos no cambian')
        check(not errs, f'{label}: sin errores {errs}')
        ctx.close()
    print('\n== Avisos del navegador: otros casos')
    # Día siguiente con avisos activos: avisa al abrir, una vez
    ctx, page, errs = new_page(b, 390, 844, seed=datos(meta={'notif': {'activo': True, 'ultimo': '2026-11-14'}}), fecha=F, init=NOTIF_MOCK % ('false', 'granted'))
    page.wait_for_timeout(300)
    check(len(notifs(page)) >= 1 and notifs(page)[-1]['t'] == 'Atrasado de prueba está vencido', 'activos: al abrir otro día avisa')
    check(get(page, 'meta')['notif']['ultimo'] == '2026-11-15' and get(page, 'meta')['schemaVersion'] == page.evaluate('SCHEMA_VERSION'), 'anota el día y conserva meta')
    check(not errs, f'sin errores {errs}'); ctx.close()
    # Otro mes: no avisa
    ctx, page, errs = new_page(b, 390, 844, seed=datos('Octubre 2026', meta={'notif': {'activo': True, 'ultimo': None}}), fecha=F, init=NOTIF_MOCK % ('false', 'granted'))
    page.wait_for_timeout(300)
    check(notifs(page) == [], 'mes que no es el actual: sin notificación')
    ctx.close()
    # Activos pero el navegador revocó el permiso: no avisa ni ofrece enlace
    ctx, page, errs = new_page(b, 390, 844, seed=datos(meta={'notif': {'activo': True, 'ultimo': None}}), fecha=F, init=NOTIF_MOCK % ('false', 'denied'))
    page.wait_for_timeout(300)
    check(notifs(page) == [] and page.locator('#aviso-vence [data-act=notif]').count() == 0, 'bloqueadas: sin notificación y sin enlace')
    page.click('.appbar [data-act=menu]'); page.wait_for_selector('.menu-item[data-run=notif]')
    check('Bloqueadas' in page.inner_text('.menu-item[data-run=notif]'), 'menú: «Bloqueadas»')
    page.click('.menu-item[data-run=notif]'); page.wait_for_selector('.sheet .notif-estado')
    check('Permisos' in page.inner_text('.sheet') and page.locator('.sheet [data-run=ics]').count() == 1, 'bloqueadas: explica cómo habilitarlas y ofrece el calendario')
    page.click('.sheet [data-run=ics]'); page.wait_for_timeout(200)
    check('calendario' in page.inner_text('#sheet-title').lower(), 'el enlace abre «Agregar al calendario»')
    check(not errs, f'sin errores {errs}'); ctx.close()
    # Permiso negado al pedirlo: mensaje en línea, no activa
    ctx, page, errs = new_page(b, 390, 844, seed=datos(), fecha=F, init=NOTIF_MOCK % ('false', 'default'))
    page.evaluate("(() => { const o = JSON.parse(window.name||'{}'); o.resp = 'denied'; window.name = JSON.stringify(o); })()")
    page.click('#aviso-vence [data-act=notif]'); page.wait_for_selector('.sheet .notif-estado')
    page.click('.sheet .actions button:has-text("Activar avisos")'); page.wait_for_timeout(300)
    check(page.locator('.sheet .form-err').count() == 1 and 'bloqueó' in page.inner_text('.sheet .form-err'), 'permiso negado: mensaje en la hoja')
    check(not (get(page, 'meta') or {}).get('notif', {}).get('activo') and notifs(page) == [], 'permiso negado: no se activa ni notifica')
    check(not errs, f'sin errores {errs}'); ctx.close()
    # Sin soporte (p. ej. Safari de iPhone como página)
    ctx, page, errs = new_page(b, 390, 844, seed=datos(), fecha=F, init=NOTIF_MOCK % ('true', 'default'))
    check(page.locator('#aviso-vence').count() == 1 and page.locator('#aviso-vence [data-act=notif]').count() == 0, 'sin soporte: aviso sin enlace')
    page.click('.appbar [data-act=menu]'); page.wait_for_selector('.menu-item[data-run=notif]')
    page.click('.menu-item[data-run=notif]'); page.wait_for_selector('.sheet .notif-estado')
    check('no permite' in page.inner_text('.sheet') and 'pantalla de inicio' in page.inner_text('.sheet'), 'sin soporte: lo explica')
    no_hscroll(page, 390, 'notif sin soporte')
    check(not errs, f'sin errores {errs}'); ctx.close()

def anticipo(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    g = lambda i, n, m, v: {'id': i, 'nombre': n, 'estimado': m, 'categoria': 'servicios', 'vence': v, 'nota': ''}
    gs = [g('ga', 'Atrasado de prueba', 11000, 10), g('gb', 'Luz de prueba', 20000, 15), g('gc', 'Cuota de prueba', 30000, 17),
          g('gd', 'Gas de prueba', 4000, 19), g('ge', 'Club de prueba', 5000, 21), g('gx', 'Lejano de prueba', 10000, 25)]
    def datos(mes='Noviembre 2026', meta=None):
        d = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs},
             'current': {'mesLabel': mes, 'gastos': {x['id']: {'real': '', 'pagado': False} for x in gs}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
             'history': []}
        if meta is not None: d['meta'] = {'schemaVersion': 1, 'appVersion': '2.4', 'vistoNovedades': ['2.4'], 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}, **meta}
        return d
    filas = lambda page: page.evaluate("[...document.querySelectorAll('#aviso-vence .va-row')].map(e=>e.dataset.key.slice(3))")
    pronto = lambda page, d: page.locator(f'.cal-d[data-i="{d}"] .cal-dots i.pronto').count() > 0
    F = '2026-11-15T10:00:00'
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark'), (390, 844, 'dark'), (1280, 900, 'light')]:
        label = f'anticipo {w} {theme}'
        print(f'\n== Anticipación del aviso (v2.5) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=datos(meta={}), fecha=F)
        antes = (get(page, 'config'), get(page, 'current'))
        check(filas(page) == ['ga', 'gb', 'gc'], f'{label}: por defecto avisa 3 días antes ({filas(page)})')
        link = page.locator('#aviso-vence [data-act=anticipo]')
        check(link.count() == 1 and link.inner_text() == 'Avisar 3 días antes · cambiar', f'{label}: enlace en el aviso')
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet .menu-item[data-run=anticipo]')
        check('Te avisa 3 días antes del vencimiento' in page.inner_text('.menu-item[data-run=anticipo]'), f'{label}: opción en el menú con el valor')
        page.click('.menu-item[data-run=anticipo]'); page.wait_for_selector('.sheet .ant-opts'); page.wait_for_timeout(300)
        check(page.evaluate("document.querySelector('.sheet [name=dias]:checked').value") == '3', f'{label}: la hoja marca 3')
        prev = page.inner_text('#ant-prev').replace('\xa0', ' ')
        check('3 gastos' in prev and '$ 61.000' in prev, f'{label}: vista previa con 3 días ({prev[:80]!r})')
        page.click('.ant-opt:has(input[value="7"])'); page.wait_for_timeout(150)
        prev = page.inner_text('#ant-prev').replace('\xa0', ' ')
        check('Con 7 días' in prev and '5 gastos' in prev and '$ 70.000' in prev and 'Club de prueba · Vence en 6 días' in prev and 'Lejano' not in prev, f'{label}: vista previa cambia a 7 ({prev[:140]!r})')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja {[(o["t"], o["r"]) for o in malos]}')
        no_hscroll(page, w, label + ' hoja')
        page.screenshot(path=str(SHOTS / f'anticipo-hoja-{w}-{theme}.png'))
        page.click('.sheet .actions button:has-text("Guardar")'); page.wait_for_timeout(300)
        check(get(page, 'meta').get('aviso') == {'dias': 7}, f'{label}: guarda meta.aviso ({get(page, "meta").get("aviso")})')
        check(page.locator('.sheet').count() == 0 and 'te avisamos 7 días antes' in page.inner_text('#toast'), f'{label}: cierra y avisa')
        check(filas(page) == ['ga', 'gb', 'gc', 'gd', 'ge'], f'{label}: el aviso suma lo de 4 y 6 días ({filas(page)})')
        check(link.inner_text() == 'Avisar 7 días antes · cambiar', f'{label}: el enlace muestra 7')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'anticipo-aviso-{w}-{theme}.png'))
        page.click('#aviso-vence [data-act=ver-cal]'); page.wait_for_timeout(200)
        check(pronto(page, 21) and not pronto(page, 25), f'{label}: en el calendario el 21 «vence pronto» y el 25 no')
        page.reload(); page.wait_for_selector('.hero'); page.wait_for_timeout(200)
        check(filas(page) == ['ga', 'gb', 'gc', 'gd', 'ge'], f'{label}: se recuerda al recargar')
        # Cambiar a 1 desde el aviso, con el teclado
        page.click('#aviso-vence [data-act=anticipo]'); page.wait_for_selector('.sheet .ant-opts'); page.wait_for_timeout(300)
        page.focus('.sheet [name=dias]:checked'); page.keyboard.press('ArrowLeft'); page.keyboard.press('ArrowLeft'); page.keyboard.press('ArrowLeft'); page.wait_for_timeout(150)
        check(page.evaluate("document.querySelector('.sheet [name=dias]:checked').value") == '1' and 'Con 1 día' in page.inner_text('#ant-prev'), f'{label}: con flechas se elige 1 y cambia la vista previa')
        page.keyboard.press('Enter'); page.wait_for_timeout(300)
        check(get(page, 'meta')['aviso'] == {'dias': 1} and filas(page) == ['ga', 'gb'], f'{label}: con 1 día solo vencido y hoy ({filas(page)})')
        # Cancelar no cambia
        page.click('#aviso-vence [data-act=anticipo]'); page.wait_for_selector('.sheet .ant-opts'); page.wait_for_timeout(300)
        page.click('.ant-opt:has(input[value="5"])'); page.click('.sheet .actions button:has-text("Cancelar")'); page.wait_for_timeout(200)
        check(get(page, 'meta')['aviso'] == {'dias': 1} and filas(page) == ['ga', 'gb'], f'{label}: «Cancelar» no cambia nada')
        check((get(page, 'config'), get(page, 'current')) == antes, f'{label}: los datos no cambian')
        check(not errs, f'{label}: sin errores {errs}')
        ctx.close()
    print('\n== Anticipación del aviso: otros casos')
    ctx, page, errs = new_page(b, 390, 844, seed=datos(meta={'aviso': {'dias': 4}}), fecha=F)
    check(filas(page) == ['ga', 'gb', 'gc'], 'valor inválido guardado (4): usa 3')
    check(not errs, f'sin errores {errs}'); ctx.close()
    ctx, page, errs = new_page(b, 390, 844, seed=datos(meta={'aviso': {'dias': 5}}), fecha=F)
    check(filas(page) == ['ga', 'gb', 'gc', 'gd'], 'guardado 5: suma lo de 4 días, no lo de 6')
    check(not errs, f'sin errores {errs}'); ctx.close()
    # Notificaciones con 7 días: texto de la hoja, enlace y contenido
    ctx, page, errs = new_page(b, 390, 844, seed=datos(meta={'aviso': {'dias': 7}, 'notif': {'activo': True, 'ultimo': None}}), fecha=F, init=NOTIF_MOCK % ('false', 'granted'))
    n = page.evaluate("JSON.parse(JSON.parse(window.name||'{}').notifs||'[]')")
    body = (n[-1]['body'] if n else '').replace('\xa0', ' ')
    check('Gas de prueba · Vence en 4 días' in body and 'y 1 más' in body and 'Total a pagar: $ 70.000' in body, f'la notificación usa 7 días ({body!r})')
    page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet .menu-item[data-run=notif]')
    page.click('.menu-item[data-run=notif]'); page.wait_for_selector('.sheet .notif-estado'); page.wait_for_timeout(300)
    check('los próximos 7 días' in page.inner_text('.sheet'), 'la hoja de avisos del navegador dice 7 días')
    page.click('.sheet [data-run=anticipo]'); page.wait_for_selector('.sheet .ant-opts')
    check(page.inner_text('#sheet-title') == 'Anticipación del aviso', 'desde la hoja de avisos se abre la anticipación')
    check(not errs, f'sin errores {errs}'); ctx.close()
    # Otro mes: la vista previa lo explica
    ctx, page, errs = new_page(b, 390, 844, seed=datos(mes='Octubre 2026', meta={}), fecha=F)
    page.click('.appbar [data-act=menu]'); page.click('.menu-item[data-run=anticipo]'); page.wait_for_selector('#ant-prev')
    check('solo en el mes en curso' in page.inner_text('#ant-prev'), 'otro mes: la vista previa explica que el aviso es del mes en curso')
    check(not errs, f'sin errores {errs}'); ctx.close()

def frecuencia(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    g = lambda i, n, m, v: {'id': i, 'nombre': n, 'estimado': m, 'categoria': 'servicios', 'vence': v, 'nota': ''}
    gs = [g('ga', 'Luz de prueba', 20000, 20), g('gb', 'Seguro de prueba', 60000, 17), g('gc', 'Agua de prueba', 9000, 16)]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {x['id']: {'real': '', 'pagado': False} for x in gs}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [], 'meta': {'schemaVersion': 1, 'appVersion': '2.5', 'vistoNovedades': ['2.5'], 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    aviso = lambda page: page.evaluate("[...document.querySelectorAll('#aviso-vence .va-row')].map(e=>e.dataset.key.slice(3))")
    def editar(page, id, frec, mes=None):
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        page.click(f'.row-main[data-act=edit-gasto][data-id={id}]'); page.wait_for_selector('.sheet [name=frecuencia]')
        page.select_option('.sheet [name=frecuencia]', frec)
        if mes is not None: page.select_option('.sheet [name=mesPago]', str(mes))
        page.wait_for_timeout(150)
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'frecuencia {w} {theme}'
        print(f'\n== Frecuencia de cada gasto (v2.6) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        cfg = get(page, 'config')
        check(all(x['frecuencia'] == 'mensual' and x['mesPago'] is None for x in cfg['gastos']) and [x['id'] for x in cfg['gastos']] == ['ga', 'gb', 'gc']
              and all(cfg['gastos'][k]['estimado'] == gs[k]['estimado'] and cfg['gastos'][k]['vence'] == gs[k]['vence'] for k in range(3)), f'{label}: esquema 1 migra a mensual sin perder nada')
        check(get(page, 'meta')['schemaVersion'] >= 2 and get(page, 'pre-migracion-esquema-1') is not None, f'{label}: esquema 2 (o más) y copia pre-migración')
        check(page.evaluate('totals().fijos') == 89000 and page.evaluate('totals().nFijos') == 3, f'{label}: totales iguales tras migrar')
        # Hoja: mensual oculta «Se paga en»
        editar(page, 'gb', 'mensual')
        check(page.locator('#f-mespago').is_hidden() and page.inner_text('#lbl-est') == 'Estimado mensual', f'{label}: mensual sin «Se paga en»')
        page.select_option('.sheet [name=frecuencia]', 'trimestral'); page.select_option('.sheet [name=mesPago]', '0'); page.wait_for_timeout(150)
        hint = page.inner_text('#frec-hint')
        check(page.locator('#f-mespago').is_visible() and 'enero, abril, julio y octubre' in hint and 'enero 2027' in hint, f'{label}: el texto explica meses y próximo pago ({hint!r})')
        check(page.inner_text('#lbl-est') == 'Estimado por pago' and page.locator('#f-real').is_hidden(), f'{label}: «Estimado por pago» y sin «Real este mes» si no toca')
        u = page.get_attribute('.sheet .btn-gcal', 'href') or ''
        check('dates=20270117%2F20270118' in u, f'{label}: Google Calendar apunta al próximo pago (enero)')
        page.screenshot(path=str(SHOTS / f'frec-hoja-{w}-{theme}.png'))
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        x = [x for x in get(page, 'config')['gastos'] if x['id'] == 'gb'][0]
        check(x['frecuencia'] == 'trimestral' and x['mesPago'] == 0, f'{label}: se guarda frecuencia y mes ({x})')
        # Lista: aparte, con próximo
        fuera = page.locator('.row.is-off[data-key=g-gb]')
        check(fuera.count() == 1 and 'Próximo: enero 2027' in fuera.inner_text() and 'Trimestral' in fuera.inner_text() and fuera.locator('button.check').count() == 0, f'{label}: en Gastos fijos se ve aparte, sin tilde y con el próximo pago')
        check('no se pagan en noviembre' in page.inner_text('.fuera-h').lower(), f'{label}: título de la sección aparte')
        check(page.evaluate('totals().fijos') == 29000 and page.evaluate('totals().nFijos') == 2, f'{label}: no suma este mes')
        # bimestral que toca (septiembre → noviembre)
        editar(page, 'gc', 'bimestral', 8)
        check('Este mes (noviembre) toca' in page.inner_text('#frec-hint') and page.locator('#f-real').is_visible(), f'{label}: bimestral desde septiembre toca en noviembre')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check('Bimestral' in page.inner_text('[data-key=g-gc]') and page.locator('.row.is-off[data-key=g-gc]').count() == 0, f'{label}: el que toca lleva la etiqueta y se tilda normal')
        page.screenshot(path=str(SHOTS / f'frec-lista-{w}-{theme}.png'), full_page=True)
        no_hscroll(page, w, label)
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Gastos fijos {malos[:3]}')
        # Calendario sin el trimestral
        page.click('[data-act=vista][data-f=cal]'); page.wait_for_timeout(200)
        check(page.locator('.cal-d[data-i="17"] .cal-dots i').count() == 0 and page.locator('.cal-d[data-i="16"] .cal-dots i').count() == 1, f'{label}: el calendario no muestra lo que no toca')
        page.click('[data-act=vista][data-f=lista]')
        # Resumen
        page.click('.nav [data-tab=resumen]'); page.wait_for_timeout(200)
        check(page.locator('.grid [data-key=g-gb]').count() == 0 and '1 gasto no se paga este mes' in page.inner_text('.fuera-nota'), f'{label}: Resumen sin el trimestral y con la nota')
        check(aviso(page) == ['gc'], f'{label}: el aviso no incluye lo que no toca (el 17) y sí el bimestral del 16 ({aviso(page)})')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Resumen {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'frec-resumen-{w}-{theme}.png'), full_page=True)
        # Recargar
        page.reload(); page.wait_for_selector('.hero')
        check(page.evaluate('totals().fijos') == 29000 and page.locator('.grid [data-key=g-gb]').count() == 0, f'{label}: se recuerda al recargar')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    # Diciembre: no tocan el trimestral (ene/abr/jul/oct) ni el bimestral (sep/nov/ene…); al cerrar, en enero tocan los tres
    print('\n== Frecuencia: cierre de mes y respaldo')
    s2 = json.loads(json.dumps(seed)); s2['meta']['schemaVersion'] = 2
    s2['config']['gastos'][1].update(frecuencia='trimestral', mesPago=0); s2['config']['gastos'][2].update(frecuencia='bimestral', mesPago=8)
    s2['config']['gastos'][0].update(frecuencia='mensual', mesPago=None)
    s2['current']['mesLabel'] = 'Diciembre 2026'
    ctx, page, errs = new_page(b, 390, 844, seed=s2, fecha='2026-12-10T10:00:00')
    check(page.evaluate('totals().nFijos') == 1, 'diciembre: solo toca el mensual')
    page.click('#close-mobile'); page.wait_for_selector('.sheet'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
    check(get(page, 'current')['mesLabel'] == 'Enero 2027' and page.evaluate('totals().nFijos') == 3, 'enero: tocan el mensual, el trimestral y el bimestral')
    check(get(page, 'history')[0]['gastos'] == 20000, 'el historial de diciembre solo sumó lo que tocaba')
    # Restaurar un respaldo del esquema 1 (pegado)
    rsp = json.dumps({'version': 2, 'schemaVersion': 1, 'config': seed['config'], 'current': seed['current'], 'history': []})
    page.click('.appbar [data-act=menu]'); page.click('.menu-item[data-run=pegar]'); page.wait_for_selector('.sheet textarea')
    page.fill('.sheet textarea', rsp); page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
    check(all(x['frecuencia'] == 'mensual' for x in get(page, 'config')['gastos']), 'respaldo del esquema 1 restaurado queda mensual')
    check(not errs, f'sin errores {errs}'); ctx.close()

def provision(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    def g(i, n, m, v, fr='mensual', mp=None): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': 'servicios', 'vence': v, 'nota': '', 'frecuencia': fr, 'mesPago': mp}
    base = [g('ga', 'Luz de prueba', 20000, 20)]
    seed = lambda gs: {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {x['id']: {'real': '', 'pagado': False} for x in gs}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [], 'meta': {'schemaVersion': 2, 'appVersion': '2.7', 'vistoNovedades': ['2.7'], 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    print('\n== Provisión sugerida (v2.7): sin gastos no mensuales')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(base), fecha=F)
    check(page.locator('[data-key=prov-res]').count() == 0, 'Resumen sin nota de provisión')
    page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
    check(page.locator('#provision').count() == 0, 'Gastos fijos sin tarjeta de provisión')
    check(not errs, f'sin errores {errs}'); ctx.close()
    gs = base + [g('gb', 'Seguro de prueba', 120000, 10, 'anual', 2), g('gc', 'Patente de prueba', 30001, 25, 'trimestral', 1)]
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'provisión {w} {theme}'
        print(f'\n== Provisión sugerida (v2.7) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed(gs), fecha=F)
        cfg0 = get(page, 'config')
        t = page.evaluate('totals()')
        check(t['fijos'] == 50001, f'{label}: totales sin cambios (la provisión no suma) {t["fijos"]}')
        l = page.evaluate('provisiones().map(o=>({id:o.x.id,m:o.mensual,k:o.k,j:o.juntado}))')
        check(l == [{'id': 'gc', 'm': 10001, 'k': 0, 'j': 30001}, {'id': 'gb', 'm': 10000, 'k': 4, 'j': 80000}], f'{label}: cálculo y orden {l}')
        pr = page.evaluate('provResumen(totals())')
        check(pr['total'] == 20001 and pr['ahorro'] == t['ahorro'] + 30001 - 20001, f'{label}: total y ahorro parejo {pr}')
        nota = page.inner_text('[data-key=prov-res]')
        check('$ 20.001' in nota.replace('\xa0', ' ') and 'los 2 gastos no mensuales' in nota and 'Ver detalle' in nota, f'{label}: nota en Resumen ({nota!r})')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Resumen {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'prov-resumen-{w}-{theme}.png'), full_page=True)
        page.click('[data-act=ver-prov]'); page.wait_for_timeout(700)
        check(page.evaluate('ui.tab') == 'fijos' and page.locator('#provision').is_visible(), f'{label}: «Ver detalle» lleva a la tarjeta')
        top = page.evaluate("document.getElementById('provision').getBoundingClientRect().top")
        check(-5 <= top < h / 2, f'{label}: la tarjeta queda a la vista (top {top})')
        card = page.inner_text('#provision').replace('\xa0', ' ')
        check('Provisión sugerida' in card and '$ 20.001' in card and '2 gastos no mensuales' in card, f'{label}: encabezado y total')
        rb = page.inner_text('[data-key=p-gb]').replace('\xa0', ' ')
        check('$ 10.000' in rb and 'marzo 2027' in rb and 'faltan 4 meses' in rb and '$ 80.000 de $ 120.000' in rb, f'{label}: fila del anual ({rb!r})')
        rc = page.inner_text('[data-key=p-gc]').replace('\xa0', ' ')
        check('$ 10.001' in rc and 'se paga este mes' in rc and 'completos' in rc, f'{label}: fila del trimestral que toca ({rc!r})')
        wb = page.evaluate("document.querySelector('[data-key=p-gb] .prov-bar i').style.width")
        check(wb.startswith('66.7'), f'{label}: barra al 66,7 % ({wb})')
        check('Apartá $ 10.000/mes' in page.inner_text('.row.is-off[data-key=g-gb]').replace('\xa0', ' '), f'{label}: la fila aparte dice cuánto apartar')
        no_hscroll(page, w, label)
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Gastos fijos {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'prov-fijos-{w}-{theme}.png'), full_page=True)
        # Hoja: texto con lo escrito
        page.click('.row-main[data-act=edit-gasto][data-id=gb]'); page.wait_for_selector('.sheet #frec-hint')
        hint = page.inner_text('#frec-hint').replace('\xa0', ' ')
        check('apartá $ 10.000 por mes' in hint, f'{label}: la hoja dice cuánto apartar ({hint!r})')
        page.fill('.sheet [name=estimado]', '240.000'); page.wait_for_timeout(150)
        check('apartá $ 20.000 por mes' in page.inner_text('#frec-hint').replace('\xa0', ' '), f'{label}: se recalcula con lo escrito')
        page.fill('.sheet [name=estimado]', 'abc'); page.wait_for_timeout(150)
        check('apartá' not in page.inner_text('#frec-hint'), f'{label}: con un monto inválido no sugiere')
        page.select_option('.sheet [name=frecuencia]', 'mensual'); page.wait_for_timeout(150)
        check(page.inner_text('#frec-hint') == '', f'{label}: mensual sin texto')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        check(get(page, 'config') == cfg0, f'{label}: datos intactos')
        page.reload(); page.wait_for_selector('.hero')
        check(page.locator('[data-key=prov-res]').count() == 1, f'{label}: sigue al recargar')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def debito(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    def g(i, n, m, v, deb=None):
        x = {'id': i, 'nombre': n, 'estimado': m, 'categoria': 'servicios', 'vence': v, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None}
        if deb is not None: x['debito'] = deb
        return x
    def seed(gs, sv, mes='Noviembre 2026'):
        return {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs},
                'current': {'mesLabel': mes, 'gastos': {x['id']: {'real': '', 'pagado': False} for x in gs}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
                'history': [], 'meta': {'schemaVersion': sv, 'appVersion': '2.7', 'vistoNovedades': ['2.8'], 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    aviso = lambda page: page.evaluate("[...document.querySelectorAll('#aviso-vence .va-row')].map(e=>e.dataset.key.slice(3))")
    deb = lambda page: page.evaluate("[...document.querySelectorAll('#aviso-debito .va-row')].map(e=>e.dataset.key.slice(3))")
    st = lambda page, i: get(page, 'current')['gastos'][i]
    print('\n== Débito automático (v2.8): migración y hoja')
    gs2 = [g('ga', 'Luz de prueba', 20000, 10), g('gb', 'Agua de prueba', 9000, 20)]
    ctx, page, errs = new_page(b, 390, 844, seed=seed(gs2, 2), fecha=F)
    cfg = get(page, 'config')
    check(get(page, 'meta')['schemaVersion'] >= 3 and get(page, 'pre-migracion-esquema-2') is not None, 'esquema 3 y copia pre-migración')
    check(all(x['debito'] is False for x in cfg['gastos']) and [x['estimado'] for x in cfg['gastos']] == [20000, 9000] and page.evaluate('totals().fijos') == 29000, 'migra sin débito y sin perder nada')
    check(aviso(page) == ['ga'] and page.locator('#aviso-debito').count() == 0, 'sin débito: la Luz figura vencida')
    page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
    page.click('.row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet [name=debito]')
    check(not page.is_checked('.sheet [name=debito]'), 'casilla destildada al abrir')
    page.check('.sheet [name=debito]'); page.screenshot(path=str(SHOTS / 'deb-hoja-390-light.png'))
    page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
    check([x['debito'] for x in get(page, 'config')['gastos']] == [True, False], 'se guarda el débito')
    r = page.inner_text('[data-key=g-ga]')
    check('Débito aut.' in r and '¿Se debitó? · día 10' in r, f'etiquetas en la fila ({r!r})')
    page.click('.nav [data-tab=resumen]'); page.wait_for_timeout(200)
    check(deb(page) == ['ga'] and aviso(page) == [] and '¿Se debitó Luz de prueba?' in page.inner_text('#aviso-debito'), 'pasa al aviso «¿Se debitó?» y deja de figurar vencido')
    check(not errs, f'sin errores {errs}'); ctx.close()
    gs = [g('ga', 'Luz de prueba', 20000, 10, True), g('gb', 'Gas de prueba', 15000, 12, True), g('gc', 'Agua de prueba', 9000, 16, True), g('gd', 'Expensas de prueba', 50000, 5, False)]
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'débito {w} {theme}'
        print(f'\n== Débito automático (v2.8) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed(gs, 3), fecha=F)
        cfg0 = get(page, 'config')
        check(deb(page) == ['ga', 'gb'] and aviso(page) == ['gd', 'gc'], f'{label}: a confirmar {deb(page)} y aviso {aviso(page)}')
        t = page.inner_text('#aviso-debito').replace('\xa0', ' ')
        check('¿Se debitaron 2 débitos automáticos?' in t and '$ 35.000' in t and 'Débito · día 10' in t and page.locator('[data-act=deb-todos]').count() == 1, f'{label}: título, total y filas')
        check('Se debita mañana' in page.inner_text('#aviso-vence [data-key=va-gc]'), f'{label}: el próximo dice «Se debita mañana»')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Resumen {malos[:3]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'deb-resumen-{w}-{theme}.png'), full_page=True)
        # Sí + Deshacer
        page.click('[data-act=deb-si][data-id=ga]'); page.wait_for_timeout(300)
        check(st(page, 'ga')['pagado'] is True and deb(page) == ['gb'] and '¿Se debitó Gas de prueba?' in page.inner_text('#aviso-debito'), f'{label}: «Sí» lo marca pagado')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check(st(page, 'ga')['pagado'] is False and deb(page) == ['ga', 'gb'], f'{label}: Deshacer del «Sí»')
        # No + Deshacer
        page.click('[data-act=deb-no][data-id=gb]'); page.wait_for_timeout(300)
        check(st(page, 'gb').get('debNo') is True and deb(page) == ['ga'] and aviso(page) == ['gd', 'gb', 'gc'] and 'Vencido' in page.inner_text('#aviso-vence [data-key=va-gb]'), f'{label}: «No» lo vuelve vencido ({aviso(page)})')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check('debNo' not in st(page, 'gb') and deb(page) == ['ga', 'gb'], f'{label}: Deshacer del «No»')
        # Calendario
        page.click('.nav [data-tab=fijos]'); page.click('[data-act=vista][data-f=cal]'); page.wait_for_timeout(200)
        check(page.locator('.cal-d[data-i="10"] .cal-dots i.conf').count() == 1 and page.locator('.cal-d[data-i="5"] .cal-dots i.vencido').count() == 1, f'{label}: calendario con «a confirmar»')
        check('débito a confirmar' in (page.get_attribute('.cal-d[data-i="10"]', 'aria-label') or ''), f'{label}: nombre accesible del día')
        page.click('[data-act=vista][data-f=lista]'); page.wait_for_timeout(150)
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Gastos fijos {malos[:3]}')
        page.click('.nav [data-tab=resumen]'); page.wait_for_timeout(200)
        # Todos
        page.click('[data-act=deb-todos]'); page.wait_for_timeout(300)
        check(st(page, 'ga')['pagado'] and st(page, 'gb')['pagado'] and page.locator('#aviso-debito').count() == 0, f'{label}: «Se debitaron todos»')
        page.reload(); page.wait_for_selector('.hero')
        check(st(page, 'ga')['pagado'] and page.locator('#aviso-debito').count() == 0 and get(page, 'config') == cfg0, f'{label}: se recuerda al recargar y la configuración no cambia')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    print('\n== Débito automático: otro mes y mes nuevo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(gs, 3, 'Octubre 2026'), fecha=F)
    check(page.locator('#aviso-debito').count() == 0 and page.evaluate('debitosAConfirmar().length') == 0, 'otro mes: sin pregunta')
    check(not errs, f'sin errores {errs}'); ctx.close()
    s3 = seed(gs, 3); s3['current']['gastos']['gb']['debNo'] = True
    ctx, page, errs = new_page(b, 390, 844, seed=s3, fecha=F)
    check('gb' in aviso(page) and deb(page) == ['ga'], '«No se debitó» guardado se respeta')
    page.click('#close-mobile'); page.wait_for_selector('.sheet'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
    c = get(page, 'current')
    check(c['mesLabel'] == 'Diciembre 2026' and all('debNo' not in v and v['pagado'] is False for v in c['gastos'].values()), 'el mes nuevo arranca sin «No se debitó»')
    check(all(x['debito'] == (x['id'] != 'gd') for x in get(page, 'config')['gastos']), 'el débito sigue configurado en el mes nuevo')
    check(not errs, f'sin errores {errs}'); ctx.close()

def orden(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    def g(i, n, m, c, v, frec='mensual', mp=None):
        return {'id': i, 'nombre': n, 'estimado': m, 'categoria': c, 'vence': v, 'nota': '', 'frecuencia': frec, 'mesPago': mp, 'debito': False}
    gs = [g('ga', 'Luz de prueba', 20000, 'servicios', 20), g('gb', 'Alquiler de prueba', 300000, 'hogar', 1),
          g('gc', 'Agua de prueba', 9000, 'servicios', ''), g('gd', 'Colegio de prueba', 80000, 'educacion', 5),
          g('ge', 'Seguro de prueba', 120000, 'transporte', 10, 'anual', 2), g('gf', 'Patente de prueba', 40000, 'transporte', 15, 'semestral', 0)]
    def seed(gs, meta_extra=None):
        cur = {x['id']: {'real': '', 'pagado': False} for x in gs}
        if 'ga' in cur: cur['ga']['real'] = 95000
        if 'gd' in cur: cur['gd']['pagado'] = True
        meta = {'schemaVersion': 3, 'appVersion': '2.8', 'vistoNovedades': ['2.9'], 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}
        meta.update(meta_extra or {})
        return {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs},
                'current': {'mesLabel': 'Noviembre 2026', 'gastos': cur, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
                'history': [], 'meta': meta}
    F = '2026-11-15T10:00:00'
    lista = lambda page: page.evaluate("[...document.querySelectorAll('#app .card .row[data-key^=g-]:not(.is-off)')].map(e=>e.dataset.key.slice(2))")
    fuera = lambda page: page.evaluate("[...document.querySelectorAll('#app .card .row.is-off[data-key^=g-]')].map(e=>e.dataset.key.slice(2))")
    reord = lambda page: page.evaluate("[...document.querySelectorAll('#app .reord-row')].map(e=>e.dataset.key.slice(2))")
    ids = lambda page: [x['id'] for x in get(page, 'config')['gastos']]
    def elegir(page, k):
        page.click('#app [data-act=orden]'); page.wait_for_selector('.sheet [name=orden]')
        page.check(f'.sheet [name=orden][value={k}]'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
    esperado = {'manual': (['ga', 'gb', 'gc', 'gd'], ['ge', 'gf']), 'vence': (['gb', 'gd', 'ga', 'gc'], ['gf', 'ge']),
                'monto': (['gb', 'ga', 'gd', 'gc'], ['ge', 'gf']), 'nombre': (['gc', 'gb', 'gd', 'ga'], ['gf', 'ge']),
                'categoria': (['gd', 'gb', 'gc', 'ga'], ['gf', 'ge'])}
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'orden {w} {theme}'
        print(f'\n== Orden de gastos fijos (v2.9) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed(gs), fecha=F)
        cfg0 = get(page, 'config'); cur0 = get(page, 'current')
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        check(page.locator('#app .orden-bar').count() == 1 and 'Manual' in page.inner_text('#app .orden-btn'), f'{label}: barra de orden con «Manual» por defecto')
        check((lista(page), fuera(page)) == esperado['manual'], f'{label}: manual = orden guardado {lista(page)} {fuera(page)}')
        page.click('#app [data-act=orden]'); page.wait_for_selector('.sheet [name=orden]')
        check(page.locator('.sheet [name=orden]').count() == 5 and page.is_checked('.sheet [name=orden][value=manual]'), f'{label}: hoja con 5 opciones y la actual marcada')
        page.wait_for_timeout(400); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'orden-hoja-{w}-{theme}.png'))
        page.check('.sheet [name=orden][value=monto]'); page.click('.sheet .btn.ghost:has-text("Cancelar")'); page.wait_for_timeout(300)
        check(lista(page) == esperado['manual'][0] and 'orden' not in get(page, 'meta'), f'{label}: «Cancelar» no cambia nada')
        for k in ['vence', 'monto', 'nombre', 'categoria']:
            elegir(page, k)
            check((lista(page), fuera(page)) == esperado[k], f'{label}: orden {k} {lista(page)} {fuera(page)}')
            check(get(page, 'meta').get('orden') == {'modo': k} and k.replace('categoria', 'Categoría').replace('vence', 'Vencimiento').capitalize()[:4] in page.inner_text('#app .orden-btn'), f'{label}: {k} guardado y visible en el botón')
        check(get(page, 'config') == cfg0 and get(page, 'current') == cur0, f'{label}: ordenar no toca los datos')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la lista {malos[:3]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'orden-lista-{w}-{theme}.png'), full_page=True)
        page.click('[data-act=filtro][data-f=pend]'); page.wait_for_timeout(150)
        check(lista(page) == ['gb', 'gc', 'ga'] and fuera(page) == [], f'{label}: con «Pendientes» respeta el orden {lista(page)}')
        page.click('[data-act=filtro][data-f=todos]'); page.wait_for_timeout(150)
        page.reload(); page.wait_for_selector('.hero'); page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        check(lista(page) == esperado['categoria'][0], f'{label}: se recuerda al recargar')
        # Reordenar
        page.click('#app [data-act=reordenar]'); page.wait_for_timeout(300)
        check(reord(page) == ids(page) == ['ga', 'gb', 'gc', 'gd', 'ge', 'gf'] and get(page, 'meta')['orden'] == {'modo': 'manual'}, f'{label}: «Reordenar» muestra todos en el orden guardado y pasa a manual')
        check(page.is_disabled('[data-act=mover][data-id=ga][data-f="-1"]') and page.is_disabled('[data-act=mover][data-id=gf][data-f="1"]') and page.locator('#app .mv:not([disabled])').count() == 10, f'{label}: primera y última flecha deshabilitadas')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA al reordenar {malos[:3]}')
        no_hscroll(page, w, label + ' reordenar')
        page.click('[data-act=mover][data-id=ga][data-f="1"]'); page.wait_for_timeout(300)
        check(ids(page) == ['gb', 'ga', 'gc', 'gd', 'ge', 'gf'] and reord(page) == ids(page), f'{label}: bajar con clic guarda {ids(page)}')
        check('Luz de prueba quedó en el lugar 2 de 6' in page.inner_text('#reord-estado'), f'{label}: mensaje de estado')
        page.focus('[data-act=mover][data-id=ga][data-f="1"]'); page.keyboard.press('Enter'); page.wait_for_timeout(300)
        check(ids(page)[2] == 'ga' and page.evaluate("document.activeElement.matches('[data-act=mover][data-id=ga][data-f=\"1\"]')"), f'{label}: con teclado y el foco sigue al gasto')
        for _ in range(2):
            page.click('[data-act=mover][data-id=ga][data-f="-1"]'); page.wait_for_timeout(300)
        check(ids(page)[0] == 'ga' and page.evaluate("document.activeElement.matches('[data-act=mover][data-id=ga][data-f=\"1\"]')"), f'{label}: al llegar arriba el foco pasa a «Bajar»')
        page.click('[data-act=mover][data-id=gf][data-f="-1"]'); page.wait_for_timeout(300)
        nuevo = ['ga', 'gb', 'gc', 'gd', 'gf', 'ge']
        check(ids(page) == nuevo, f'{label}: subir el último {ids(page)}')
        idb = page.evaluate("new Promise(r=>{const q=indexedDB.open('control-mensual');q.onsuccess=()=>{const t=q.result.transaction('kv').objectStore('kv').get('config');t.onsuccess=()=>{r(JSON.parse(t.result).gastos.map(x=>x.id));q.result.close();};};})")
        check(idb == nuevo, f'{label}: el nuevo orden está en IndexedDB')
        cfg1 = get(page, 'config')
        check(sorted(cfg1['gastos'], key=lambda x: x['id']) == sorted(cfg0['gastos'], key=lambda x: x['id']) and get(page, 'current') == cur0, f'{label}: reordenar no pierde ni cambia ningún gasto')
        page.screenshot(path=str(SHOTS / f'orden-reordenar-{w}-{theme}.png'), full_page=True)
        page.click('#app .card-h [data-act=reordenar-fin]'); page.wait_for_timeout(300)
        check(page.locator('#app .reord-row').count() == 0 and lista(page) == ['ga', 'gb', 'gc', 'gd'] and fuera(page) == ['gf', 'ge'] and 'Manual' in page.inner_text('#app .orden-btn'), f'{label}: «Listo» vuelve a la lista en el orden nuevo')
        page.reload(); page.wait_for_selector('.hero'); page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        check(fuera(page) == ['gf', 'ge'], f'{label}: el orden manual se recuerda al recargar')
        page.click('#app [data-act=reordenar]'); page.wait_for_timeout(200)
        page.click('.nav [data-tab=resumen]'); page.wait_for_timeout(150); page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        check(page.locator('#app .reord-row').count() == 0, f'{label}: cambiar de pestaña sale de «Reordenar»')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    print('\n== Orden: menú, valor inválido y un solo gasto')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(gs, {'orden': {'modo': 'cualquiera'}}), fecha=F)
    check(page.evaluate('ui.orden') == 'manual', 'valor inválido → manual')
    page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run=orden]')
    check('Orden: manual' in page.inner_text('.sheet [data-run=orden]'), 'opción en el menú con el orden actual')
    page.click('.sheet [data-run=orden]'); page.wait_for_selector('.sheet [name=orden]'); page.wait_for_timeout(300)
    check(page.evaluate('ui.tab') == 'fijos' and page.locator('.sheet [name=orden]').count() == 5, 'el menú lleva a Gastos fijos y abre la hoja')
    page.click('.sheet #ord-manual'); page.wait_for_timeout(400)
    check(page.locator('#app .reord-row').count() == 6, '«Reordenar a mano» desde la hoja')
    check(not errs, f'sin errores {errs}'); ctx.close()
    ctx, page, errs = new_page(b, 390, 844, seed=seed([gs[0]]), fecha=F)
    page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
    check(page.locator('#app .orden-bar').count() == 0, 'con un solo gasto no aparece la barra de orden')
    check(not errs, f'sin errores {errs}'); ctx.close()

def instalar(b):
    BIP = """() => { const e = new Event('beforeinstallprompt', {cancelable: true}); window.__prompt = 0;
        e.prompt = () => { window.__prompt++; return Promise.resolve(); }; e.userChoice = Promise.resolve({outcome: 'accepted'}); dispatchEvent(e); }"""
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'instalar {w} {theme}'
        print(f'\n== Instalar app (v2.10) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed={})
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run]')
        check(page.get_attribute('.sheet .menu-item >> nth=0', 'data-run') == 'instalar' and 'Instalar app' in page.inner_text('.sheet [data-run=instalar]'), f'{label}: primera opción del menú')
        page.click('.sheet [data-run=instalar]'); page.wait_for_selector('.sheet .inst-url')
        t = page.inner_text('.sheet')
        check('gpereira-ucip.github.io/control-de-gastos' in t and 'Ojo con los datos' in t and page.get_attribute('.sheet .inst-url a', 'href') == 'https://gpereira-ucip.github.io/control-de-gastos/', f'{label}: como archivo da la dirección web y avisa de los datos')
        page.click('#inst-copiar'); page.wait_for_timeout(200)
        check(page.inner_text('.sheet .inst-msg') != '', f'{label}: «Copiar» responde')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA {malos[:3]}')
        no_hscroll(page, w, label)
        page.wait_for_timeout(400); page.screenshot(path=str(SHOTS / f'instalar-{w}-{theme}.png'))
        page.keyboard.press('Escape'); page.wait_for_timeout(200)
        page.evaluate(BIP)
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run=instalar]')
        check('pantalla de inicio' in page.inner_text('.sheet [data-run=instalar]'), f'{label}: con el evento cambia el texto')
        page.click('.sheet [data-run=instalar]'); page.wait_for_timeout(300)
        check(page.evaluate('window.__prompt') == 1 and 'Instalando' in page.inner_text('#toast') and page.locator('.sheet').count() == 0, f'{label}: un toque abre la instalación del navegador')
        page.click('.appbar [data-act=menu]'); page.click('.sheet [data-run=instalar]'); page.wait_for_selector('.sheet .inst-url')
        check(page.evaluate('window.__prompt') == 1, f'{label}: el evento se usa una sola vez; después explica')
        page.keyboard.press('Escape')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    print('\n== Instalar: ya instalada')
    ctx, page, errs = new_page(b, 390, 844, seed={}, init="""(()=>{ const mm = window.matchMedia; window.matchMedia = q => q.includes('standalone') ? {matches: true, media: q, addEventListener(){}, removeEventListener(){}} : mm.call(window, q); })()""")
    page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run=instalar]')
    check('Ya la estás usando instalada' in page.inner_text('.sheet [data-run=instalar]'), 'el menú dice que ya está instalada')
    page.click('.sheet [data-run=instalar]'); page.wait_for_timeout(300)
    check('Ya estás usando Control Mensual instalada' in page.inner_text('.sheet'), 'la hoja lo explica')
    check(not errs, f'sin errores {errs}'); ctx.close()

def analisis(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    def g(i, n, m, c, v):
        return {'id': i, 'nombre': n, 'estimado': m, 'categoria': c, 'vence': v, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}
    def seed(sv=4, pres=None, mes='Noviembre 2026', hist=True):
        gs = [g('ga', 'Alquiler de prueba', 300000, 'hogar', ''), g('gb', 'Luz de prueba', 20000, 'servicios', '')]
        cfg = {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs}
        if pres is not None: cfg['presupuestos'] = pres
        movs = [{'id': 'm1', 'desc': 'Súper de prueba', 'monto': 50000, 'categoria': 'comida', 'fecha': '2026-11-03', 'ts': 1},
                {'id': 'm2', 'desc': 'Verdulería de prueba', 'monto': 30000, 'categoria': 'comida', 'fecha': '2026-11-10', 'ts': 2},
                {'id': 'm3', 'desc': 'Cine de prueba', 'monto': 40000, 'categoria': 'ocio', 'fecha': '2026-11-12', 'ts': 3},
                {'id': 'm4', 'desc': 'Colectivo de prueba', 'monto': 5000, 'categoria': 'transporte', 'fecha': '2026-11-12', 'ts': 4}]
        h = [{'mesLabel': 'Octubre 2026', 'ingresos': 900000, 'gastos': 390000, 'ahorro': 510000, 'guardado': '2026-11-01T10:00:00Z',
              'detalle': {'porCat': {'hogar': 300000, 'servicios': 20000, 'comida': 60000, 'salud': 10000}, 'fijos': 320000, 'variables': 70000, 'pagados': 2, 'items': 2}}] if hist else []
        return {'config': cfg, 'current': {'mesLabel': mes, 'gastos': {'ga': {'real': '', 'pagado': True}, 'gb': {'real': 25000, 'pagado': False}},
                'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': movs}, 'history': h,
                'meta': {'schemaVersion': sv, 'appVersion': '2.10', 'vistoNovedades': ['2.11'], 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    print('\n== Resumen (v2.11): migración del esquema 3')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(3), fecha=F)
    check(get(page, 'meta')['schemaVersion'] >= 4 and get(page, 'pre-migracion-esquema-3') is not None and get(page, 'config')['presupuestos'] == {}, 'esquema 4, copia pre-migración y presupuestos vacíos')
    check(page.evaluate('totals().gastos') == 450000 and len(get(page, 'config')['gastos']) == 2 and len(get(page, 'current')['movimientos']) == 4, 'no se pierde nada')
    check(page.locator('#aviso-pres').count() == 0 and 'Armar presupuesto' in page.evaluate('presCard(totals())'), 'sin topes: invitación a armar el presupuesto')
    check(page.locator('#app [data-key=pres]').count() == 0 and page.locator('#app [data-key=ritmo]').count() == 0 and page.locator('#app [data-act=analisis]').count() == 1, '(v4.0) el Resumen ya no muestra ritmo ni presupuesto: enlace «Análisis del mes»')
    check(not errs, f'sin errores {errs}'); ctx.close()
    P0 = {'comida': 100000, 'ocio': 30000}
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'resumen {w} {theme}'
        print(f'\n== Resumen y presupuesto (v2.11) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed(4, dict(P0)), fecha=F)
        page.click('#app [data-act=analisis]'); page.wait_for_selector('.sheet .an-sheet [data-key=ritmo]')
        check(txt(page, '#sheet-title') == 'Análisis del mes', f'{label}: hoja «Análisis del mes»')
        r = txt(page, '[data-key=ritmo]')
        check('Día 15 de 30' in r and '$ 28.125' in r and '$ 8.333' in r and '$ 325.000' in r and '$ 250.000' in r, f'{label}: ritmo del mes ({r!r})')
        tops = page.evaluate("[...document.querySelectorAll('[data-key=top5] .top-row')].map(e=>e.dataset.key.slice(2))")
        check(tops == ['g-ga', 'm-m1', 'm-m3', 'm-m2', 'g-gb'], f'{label}: top 5 {tops}')
        check('67 % del total' in txt(page, '[data-key="t-g-ga"]'), f'{label}: porcentaje del total')
        comp = page.evaluate("[...document.querySelectorAll('[data-key=comp] .comp-row')].map(e=>[e.dataset.key.slice(2), e.querySelector('.comp-d').textContent])")
        check([c[0] for c in comp] == ['ocio', 'comida', 'salud', 'servicios', 'transporte', 'hogar'] and comp[0][1] == '▲ nuevo' and comp[1][1] == '▲ 33 %' and comp[2][1] == '▼ 100 %' and comp[5][1] == 'igual', f'{label}: comparación {comp}')
        check('Contra Octubre 2026' in txt(page, '[data-key=comp]'), f'{label}: título de la comparación')
        pr = page.evaluate("[...document.querySelectorAll('[data-key=pres] .pres-row')].map(e=>[e.dataset.key.slice(3), e.className.split(' ').pop()])")
        check(pr == [['ocio', 'over'], ['comida', 'warn']], f'{label}: barras del presupuesto {pr}')
        check('Te pasaste $ 10.000 · 133 %' in txt(page, '[data-key=pr-ocio]') and 'Quedan $ 20.000 · 80 %' in txt(page, '[data-key=pr-comida]'), f'{label}: textos de las barras')
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Análisis del mes {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'analisis-{w}-{theme}.png'))
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        a = txt(page, '#aviso-pres')
        check('Te pasaste del presupuesto de Ocio' in a and page.locator('#aviso-pres .va-row').count() == 2 and 'danger' in page.get_attribute('#aviso-pres', 'class'), f'{label}: aviso de presupuesto')
        check(page.locator('#aviso-cierre').count() == 0, f'{label}: a mitad de mes no recuerda el cierre')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Resumen {malos[:3]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'resumen-an-{w}-{theme}.png'), full_page=True)
        # hoja del presupuesto
        page.click('#app [data-act=analisis]'); page.wait_for_selector('.sheet [data-key=pres]')
        page.click('.sheet [data-key=pres] [data-act=presupuesto]'); page.wait_for_selector('.sheet [name=p_comida]')
        check(page.input_value('.sheet [name=p_comida]') == '100.000' and page.input_value('.sheet [name=p_salud]') == '' and page.locator('.sheet .pres-fields .inp').count() == 10, f'{label}: hoja con los valores actuales')
        page.wait_for_timeout(400); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'presupuesto-hoja-{w}-{theme}.png'))
        page.fill('.sheet [name=p_salud]', 'abc'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
        check(page.locator('.sheet').count() == 1 and page.get_attribute('.sheet [name=p_salud]', 'aria-invalid') == 'true' and get(page, 'config')['presupuestos'] == P0, f'{label}: monto inválido no guarda')
        page.fill('.sheet [name=p_salud]', '20.000'); page.fill('.sheet [name=p_ocio]', ''); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check(get(page, 'config')['presupuestos'] == {'comida': 100000, 'salud': 20000} and 'pr-ocio' not in page.evaluate('presCard(totals())'), f'{label}: guarda y quita el vacío')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check(get(page, 'config')['presupuestos'] == P0, f'{label}: Deshacer vuelve al anterior')
        # registrar un gasto que pasa el tope
        page.click('.nav [data-tab=movimientos]'); page.wait_for_timeout(150)
        page.fill('#mov-form [name=desc]', 'Almacén de prueba'); page.fill('#mov-form [name=monto]', '25000'); page.select_option('#mov-form [name=categoria]', 'comida')
        page.click('#mov-form button.btn'); page.wait_for_timeout(300)
        check('Te pasaste del presupuesto de Comida' in txt(page, '#toast'), f'{label}: aviso al registrar ({txt(page, "#toast")!r})')
        page.click('.nav [data-tab=resumen]'); page.wait_for_timeout(150)
        check('Te pasaste en 2 categorías' in txt(page, '#aviso-pres'), f'{label}: el aviso se actualiza')
        page.reload(); page.wait_for_selector('.hero')
        check(get(page, 'config')['presupuestos'] == P0 and page.evaluate('presCard(totals())').count('class="pres-row') == 2, f'{label}: se recuerda al recargar')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    print('\n== Resumen: recordatorio de cierre')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(4, {}), fecha='2026-11-28T10:00:00')
    check('Faltan 2 días para fin de mes' in txt(page, '#aviso-cierre') and 'queda 1 gasto fijo' in txt(page, '#aviso-cierre'), 'faltan 2 días, con pendientes')
    rt = page.evaluate('ritmoCard(totals())')
    check('Disponible por día' in rt and '3 días que quedan' in rt, 'ritmo con los días que quedan')
    malos = page.evaluate(AUDIT_JS)
    check(not malos, f'contraste AA con el recordatorio {malos[:3]}')
    page.click('#aviso-cierre [data-act=cerrar-mes]'); page.wait_for_selector('.sheet'); 
    check('Cerrar Noviembre 2026' in page.inner_text('.sheet'), '«Cerrar» abre la hoja de cierre'); page.keyboard.press('Escape'); page.wait_for_timeout(200)
    page.click('[data-act=cierre-luego]'); page.wait_for_timeout(300)
    check(page.locator('#aviso-cierre').count() == 0 and get(page, 'meta')['cierre'] == {'pospuesto': '2026-11-28'}, '«Más tarde» lo oculta por hoy')
    page.reload(); page.wait_for_selector('.hero')
    check(page.locator('#aviso-cierre').count() == 0, 'sigue oculto al recargar el mismo día')
    check(not errs, f'sin errores {errs}'); ctx.close()
    s2 = seed(4, {}); s2['meta']['cierre'] = {'pospuesto': '2026-11-28'}
    ctx, page, errs = new_page(b, 390, 844, seed=s2, fecha='2026-11-30T10:00:00')
    check('Hoy termina noviembre' in txt(page, '#aviso-cierre'), 'otro día vuelve: «Hoy termina noviembre»')
    check(not errs, f'sin errores {errs}'); ctx.close()
    ctx, page, errs = new_page(b, 390, 844, seed=seed(4, {}, 'Octubre 2026', hist=False), fecha=F)
    check('Octubre 2026 ya terminó' in txt(page, '#aviso-cierre') and 'Mes terminado' in page.evaluate('ritmoCard(totals())') and page.evaluate('compCard(totals())') == '', 'mes pasado: recordatorio, ritmo cerrado y sin comparación')
    check(not errs, f'sin errores {errs}'); ctx.close()

def movimientos(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    movs = [{'id': 'm1', 'desc': 'Súper de prueba', 'monto': 50000, 'categoria': 'comida', 'fecha': '2026-11-03', 'ts': 1},
            {'id': 'm2', 'desc': 'Verdulería de prueba', 'monto': 30000, 'categoria': 'comida', 'fecha': '2026-11-10', 'ts': 2},
            {'id': 'm3', 'desc': 'Cine de prueba', 'monto': 40000, 'categoria': 'ocio', 'fecha': '2026-11-12', 'ts': 3}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': [], 'presupuestos': {}},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': movs},
            'history': [], 'meta': {'schemaVersion': 4, 'appVersion': '2.11', 'vistoNovedades': ['2.12'], 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    filas = lambda page: page.evaluate("[...document.querySelectorAll('#app .row[data-key^=m-]')].map(e=>e.dataset.key.slice(2))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'movimientos {w} {theme}'
        print(f'\n== Movimientos (v2.12) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        ok = True
        for tab in ['resumen', 'fijos', 'movimientos', 'historial']:
            page.click(f'.nav [data-tab={tab}]'); page.wait_for_timeout(120)
            ok = ok and page.locator('#app .fab').count() == 1 and page.is_visible('#app .fab')
        check(ok, f'{label}: «+» en todas las pestañas')
        if w < 721:
            fb, nb = page.locator('#app .fab').bounding_box(), page.locator('.nav').bounding_box()
            check(fb['y'] + fb['height'] <= nb['y'] and fb['x'] + fb['width'] <= w, f'{label}: el «+» no tapa la barra ({fb} {nb})')
        page.click('.nav [data-tab=resumen]'); page.wait_for_timeout(120)
        page.click('#app .fab'); page.click('.sheet button:has-text("Un gasto")'); page.wait_for_selector('.sheet [name=desc]')
        check('Gasto en efectivo' in page.inner_text('.sheet') and page.input_value('.sheet [name=fecha]') == '2026-11-15', f'{label}: el «+» abre la hoja con la fecha de hoy')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
        check(page.locator('.sheet').count() == 1 and page.get_attribute('.sheet [name=desc]', 'aria-invalid') == 'true' and len(get(page, 'current')['movimientos']) == 3, f'{label}: vacío no guarda')
        page.fill('.sheet [name=desc]', 'Nafta de prueba'); page.fill('.sheet [name=monto]', '12000'); page.select_option('.sheet [name=categoria]', 'transporte')
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'mov-hoja-{w}-{theme}.png'))
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        ms = get(page, 'current')['movimientos']
        check(page.locator('.sheet').count() == 0 and len(ms) == 4 and ms[-1]['desc'] == 'Nafta de prueba' and ms[-1]['monto'] == 12000 and ms[-1]['categoria'] == 'transporte' and ms[-1]['fecha'] == '2026-11-15', f'{label}: se registra desde el «+»')
        check('Gasto registrado' in txt(page, '#toast') and page.evaluate('ui.tab') == 'resumen', f'{label}: aviso y sigue en la misma pestaña')
        rec = get(page, 'meta')['movRec']
        check(len(rec) == 1 and rec[0]['d'] == 'Nafta de prueba' and rec[0]['c'] == 'transporte' and rec[0]['m'] == 12000 and rec[0]['n'] == 1, f'{label}: recuerda el gasto frecuente {rec}')
        # atajos y sugerencias
        page.click('.nav [data-tab=movimientos]'); page.wait_for_timeout(150)
        check(page.locator('#mov-form .atajo').count() == 1 and 'Nafta de prueba' in page.inner_text('#mov-form .atajo'), f'{label}: atajo en el formulario')
        opts = page.evaluate("[...document.querySelectorAll('#mov-sugs option')].map(o=>o.value)")
        check(opts[0] == 'Nafta de prueba' and 'Súper de prueba' in opts and len(opts) == 4, f'{label}: sugerencias {opts}')
        page.click('#mov-form .atajo'); page.wait_for_timeout(100)
        check(page.input_value('#mov-form [name=desc]') == 'Nafta de prueba' and page.input_value('#mov-form [name=categoria]') == 'transporte' and page.input_value('#mov-form [name=monto]') == '12.000' and page.evaluate("document.activeElement.name") == 'monto', f'{label}: el atajo completa y deja el foco en el monto')
        page.fill('#mov-form [name=monto]', '15000'); page.click('#mov-form button.btn'); page.wait_for_timeout(300)
        rec = get(page, 'meta')['movRec']
        check(rec[0]['n'] == 2 and rec[0]['m'] == 15000 and page.input_value('#mov-form [name=desc]') == '', f'{label}: segunda vez suma y actualiza el monto; formulario vacío')
        page.fill('#mov-form [name=desc]', 'nafta de prueba'); page.dispatch_event('#mov-form [name=desc]', 'change')
        check(page.input_value('#mov-form [name=categoria]') == 'transporte', f'{label}: categoría automática por la descripción')
        page.fill('#mov-form [name=desc]', '')
        # buscador
        page.click('#mov-buscar'); page.keyboard.type('super', delay=30); page.wait_for_timeout(150)
        check(filas(page) == ['m1'] and page.evaluate("document.activeElement.id") == 'mov-buscar' and '1 de 5' in txt(page, '#app .card:has(#mov-buscar) .card-h'), f'{label}: búsqueda sin acentos y foco conservado {filas(page)}')
        page.fill('#mov-buscar', ''); page.dispatch_event('#mov-buscar', 'input'); page.select_option('#mov-cat', 'comida'); page.wait_for_timeout(150)
        check(sorted(filas(page)) == ['m1', 'm2'] and '$ 80.000' in txt(page, '#app .card:has(#mov-buscar) .card-h'), f'{label}: filtro por categoría con total')
        page.fill('#mov-buscar', 'zzz'); page.dispatch_event('#mov-buscar', 'input'); page.wait_for_timeout(150)
        check(filas(page) == [] and 'Nada coincide' in txt(page, '#app'), f'{label}: sin resultados')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Movimientos {malos[:3]}')
        page.click('[data-act=mov-limpiar]'); page.wait_for_timeout(150)
        check(len(filas(page)) == 5 and page.input_value('#mov-buscar') == '' and page.input_value('#mov-cat') == '', f'{label}: «Limpiar búsqueda»')
        # repetir
        page.click('[data-act=rep-mov][data-id=m3]'); page.wait_for_timeout(300)
        ms = get(page, 'current')['movimientos']
        check(len(ms) == 6 and ms[-1]['desc'] == 'Cine de prueba' and ms[-1]['monto'] == 40000 and ms[-1]['categoria'] == 'ocio' and ms[-1]['fecha'] == '2026-11-15' and ms[-1]['id'] != 'm3', f'{label}: «Repetir» con la fecha de hoy')
        check('Repetido: Cine de prueba' in txt(page, '#toast'), f'{label}: aviso de repetido')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'mov-lista-{w}-{theme}.png'), full_page=True)
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check(len(get(page, 'current')['movimientos']) == 5, f'{label}: Deshacer del repetido')
        page.reload(); page.wait_for_selector('.hero'); page.click('.nav [data-tab=movimientos]'); page.wait_for_timeout(150)
        check(page.locator('#mov-form .atajo').count() == 1 and page.input_value('#mov-buscar') == '', f'{label}: al recargar quedan los atajos y la búsqueda vacía')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def fijos2(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    def g(i, n, m, c, v):
        return {'id': i, 'nombre': n, 'estimado': m, 'categoria': c, 'vence': v, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}
    gs = [g('ga', 'Luz de prueba', 20000, 'servicios', 20), g('gb', 'Agua de prueba', 9000, 'servicios', 3), g('gc', 'Colegio de prueba', 80000, 'educacion', 25)]
    def hh(mes, reales): return {'mesLabel': mes, 'ingresos': 900000, 'gastos': 100000, 'ahorro': 800000, 'guardado': '2026-11-01T10:00:00Z', 'detalle': {'porCat': {'servicios': 1}, 'fijos': 1, 'variables': 0, 'pagados': 1, 'items': 1, 'reales': reales}}
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs, 'presupuestos': {}},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'ga': {'real': 27000, 'pagado': False}, 'gb': {'real': 9500, 'pagado': True, 'fechaPago': '2026-11-05'}, 'gc': {'real': '', 'pagado': False}},
                        'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [hh('Octubre 2026', {'ga': 20000, 'gb': 9000}), hh('Septiembre 2026', {'ga': 18000}), hh('Agosto 2026', {'ga': 16000, 'gc': 75000}), hh('Julio 2026', {'ga': 1})],
            'meta': {'schemaVersion': 4, 'appVersion': '2.12', 'vistoNovedades': ['2.13'], 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    st = lambda page, i: get(page, 'current')['gastos'][i]
    est = lambda page: {x['id']: x['estimado'] for x in get(page, 'config')['gastos']}
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'fijos2 {w} {theme}'
        print(f'\n== Gastos fijos (v2.13) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        check('▲ 35 % vs oct' in txt(page, '#app [data-key=g-ga]') and '▲' not in txt(page, '#app [data-key=g-gb]'), f'{label}: alerta de aumento solo si sube 10 % o más')
        check(page.get_attribute('#app [data-key=g-gb] .tag.ok', 'title') == 'Pagado el 5/11', f'{label}: fecha de pago en la fila')
        page.click('#app [data-act=toggle-gasto][data-id=gc]'); page.wait_for_timeout(250)
        check(st(page, 'gc') == {'real': '', 'pagado': True, 'fechaPago': '2026-11-15'} and page.get_attribute('#app [data-key=g-gc] .tag.ok', 'title') == 'Pagado el 15/11', f'{label}: al tildar guarda la fecha de hoy')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Gastos fijos {malos[:3]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'fijos2-lista-{w}-{theme}.png'), full_page=True)
        page.click('#app [data-act=toggle-gasto][data-id=gc]'); page.wait_for_timeout(250)
        check(st(page, 'gc') == {'real': '', 'pagado': False} and 'Vence' in txt(page, '#app [data-key=g-gc]'), f'{label}: al destildar se borra la fecha')
        # hoja: sugerido y aumento
        page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #est-sug')
        check('últimos 3 meses: $ 18.000' in txt(page, '.sheet #est-sug') and page.locator('.sheet [name=fechaPago]').count() == 0, f'{label}: estimado sugerido (promedio de 3)')
        check('▲ 35 % más que en oct' in txt(page, '.sheet #aum-hint'), f'{label}: aumento en la hoja')
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'fijos2-hoja-{w}-{theme}.png'))
        page.click('.sheet #usar-sug')
        check(page.input_value('.sheet [name=estimado]') == '18.000', f'{label}: «Usar» completa el estimado')
        page.fill('.sheet [name=real]', '21000'); page.wait_for_timeout(100)
        check(txt(page, '.sheet #aum-hint') == '', f'{label}: con 5 % no marca aumento')
        page.fill('.sheet [name=real]', '27000'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check(est(page)['ga'] == 18000 and 'Luz de prueba subió 35 % respecto de oct ($ 20.000)' in txt(page, '#toast'), f'{label}: guarda y avisa del aumento ({txt(page, "#toast")!r})')
        page.click('#app .row-main[data-act=edit-gasto][data-id=gb]'); page.wait_for_selector('.sheet [name=fechaPago]')
        check(page.input_value('.sheet [name=fechaPago]') == '2026-11-05' and page.locator('.sheet #est-sug').count() == 1, f'{label}: fecha de pago editable')
        page.fill('.sheet [name=fechaPago]', '2026-11-06'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check(st(page, 'gb')['fechaPago'] == '2026-11-06' and page.get_attribute('#app [data-key=g-gb] .tag.ok', 'title') == 'Pagado el 6/11', f'{label}: fecha corregida')
        # ajuste en bloque
        page.click('#app [data-act=ajuste]'); page.wait_for_selector('.sheet [name=pct]')
        check('3 gastos · estimado total $ 107.000' in txt(page, '.sheet #aj-prev'), f'{label}: vista previa inicial')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(150)
        check(page.get_attribute('.sheet [name=pct]', 'aria-invalid') == 'true' and est(page) == {'ga': 18000, 'gb': 9000, 'gc': 80000}, f'{label}: sin porcentaje no aplica')
        page.fill('.sheet [name=pct]', '-60'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(150)
        check('entre −50 % y 100 %' in txt(page, '.sheet') and est(page)['ga'] == 18000, f'{label}: fuera de rango no aplica')
        page.fill('.sheet [name=pct]', '10'); page.wait_for_timeout(100)
        check('$ 107.000 → $ 117.700' in txt(page, '.sheet #aj-prev'), f'{label}: vista previa con el 10 % ({txt(page, ".sheet #aj-prev")!r})')
        page.wait_for_timeout(200); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en el ajuste {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'fijos2-ajuste-{w}-{theme}.png'))
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check(est(page) == {'ga': 19800, 'gb': 9900, 'gc': 88000} and '3 estimados ajustados +10 %' in txt(page, '#toast'), f'{label}: aplica a todos con redondeo')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check(est(page) == {'ga': 18000, 'gb': 9000, 'gc': 80000}, f'{label}: Deshacer')
        page.click('#app [data-act=ajuste]'); page.wait_for_selector('.sheet [name=pct]')
        page.fill('.sheet [name=pct]', '4,5'); page.select_option('.sheet [name=cat]', 'servicios'); page.uncheck('.sheet [name=redondeo]'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check(est(page) == {'ga': 18810, 'gb': 9405, 'gc': 80000}, f'{label}: una categoría, sin redondeo {est(page)}')
        check(st(page, 'ga')['real'] == 27000, f'{label}: el real del mes no cambia')
        # cierre: guarda los reales
        page.click('[data-act=cerrar-mes] >> visible=true'); page.wait_for_selector('.sheet'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        hist = get(page, 'history')
        check(hist[0]['mesLabel'] == 'Noviembre 2026' and hist[0]['detalle']['reales'] == {'ga': 27000, 'gb': 9500}, f'{label}: al cerrar guarda los reales {hist[0]["detalle"].get("reales")}')
        page.click('.nav [data-tab=fijos]'); page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #est-sug')
        check('$ 21.667' in txt(page, '.sheet #est-sug'), f'{label}: el sugerido usa el mes recién cerrado')
        page.keyboard.press('Escape')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def experiencia(b):
    import re
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    gs = [{'id': 'ga', 'nombre': 'Alquiler de prueba', 'estimado': 400000, 'categoria': 'hogar', 'vence': 10, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 1000000, 'nota': ''}], 'gastos': gs, 'presupuestos': {'comida': 300000}},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'ga': {'real': '', 'pagado': True, 'fechaPago': '2026-11-09'}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}},
                        'movimientos': [{'id': 'm1', 'desc': 'Súper de prueba', 'monto': 200000, 'categoria': 'comida', 'fecha': '2026-11-04', 'ts': 1}]},
            'history': [], 'meta': {'schemaVersion': 4, 'appVersion': '2.13', 'vistoNovedades': ['3.0'], 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    PRINT = "window.__print = 0; window.print = () => { window.__print++; };"
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    print('\n== Experiencia (v3.0): bienvenida')
    ctx, page, errs = new_page(b, 390, 844, seed={}, fecha=F)
    check(page.locator('#bienvenida').count() == 1 and get(page, 'meta')['bienvenida'] == 'pendiente', 'instalación nueva: bienvenida')
    malos = page.evaluate(AUDIT_JS)
    check(not malos, f'contraste AA en la bienvenida {malos[:3]}')
    no_hscroll(page, 390, 'bienvenida')
    page.screenshot(path=str(SHOTS / 'bienvenida-390-light.png'), full_page=True)
    page.click('[data-act=bv-ok]'); page.wait_for_timeout(300)
    check(page.locator('#bienvenida').count() == 0 and get(page, 'meta')['bienvenida'] == 'vista', '«Entendido» la cierra y lo recuerda')
    page.reload(); page.wait_for_selector('.hero')
    check(page.locator('#bienvenida').count() == 0, 'no vuelve al recargar')
    check(not errs, f'sin errores {errs}'); ctx.close()
    ctx, page, errs = new_page(b, 1280, 900, theme='dark', seed={}, fecha=F)
    malos = page.evaluate(AUDIT_JS)
    check(not malos, f'contraste AA en la bienvenida oscura {malos[:3]}')
    page.click('[data-act=bv-guia]'); page.wait_for_selector('.sheet .guia')
    check(page.locator('#bienvenida').count() == 0 and page.locator('.sheet .guia dt').count() == 6, '«Ver la guía» abre Acerca de')
    check(not errs, f'sin errores {errs}'); ctx.close()
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    check(page.locator('#bienvenida').count() == 0 and get(page, 'meta')['bienvenida'] == 'vista', 'con datos de antes no aparece')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'experiencia {w} {theme}'
        print(f'\n== Experiencia (v3.0) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F, init=PRINT)
        cfg0, cur0 = get(page, 'config'), get(page, 'current')
        # ocultar montos
        check(page.get_attribute('#btn-privado', 'aria-pressed') == 'false' and '$ 400.000' in txt(page, '.hero'), f'{label}: montos visibles por defecto')
        page.click('#btn-privado'); page.wait_for_timeout(250)
        t = txt(page, '#app')
        check(page.get_attribute('#btn-privado', 'aria-pressed') == 'true' and '$ •••' in txt(page, '.hero-num') and not re.search(r'\$\s?\d', t), f'{label}: «Ocultar montos» tapa todas las cifras')
        check(get(page, 'meta')['privado'] is True and page.get_attribute('#btn-privado', 'aria-label') == 'Mostrar montos', f'{label}: se guarda y el botón cambia')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA con montos ocultos {malos[:3]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'privado-{w}-{theme}.png'))
        ics = page.evaluate("armarICS({alarma:'1d', todos:true}).texto")
        gc = page.evaluate("decodeURIComponent(gcalURL({nombre:'X', dia:10, monto:400000}))")
        check('400.000' in ics and '•' not in ics and '400.000' in gc, f'{label}: .ics y Google Calendar siguen con cifras')
        page.reload(); page.wait_for_selector('.hero')
        check('$ •••' in txt(page, '.hero-num'), f'{label}: sigue oculto al recargar')
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run=privado]')
        check('Mostrar montos' in page.inner_text('.sheet [data-run=privado]'), f'{label}: opción en el menú')
        # informe con montos ocultos
        page.click('.sheet [data-run=informe]'); page.wait_for_selector('.sheet .summary-box')
        check('el informe sale con las cifras' in txt(page, '.sheet'), f'{label}: avisa que el informe sale con cifras')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        inf = txt(page, '#informe')
        check(page.evaluate('window.__print') == 1 and 'Informe de Noviembre 2026' in inf and '$ 1.000.000' in inf and '$ 400.000' in inf and 'Pagado el 9/11' in inf and 'Súper de prueba' in inf and '$ 300.000 (67 %)' in inf, f'{label}: informe completo con cifras reales')
        check(page.locator('#informe tbody tr').count() == 5 and not page.is_visible('#informe'), f'{label}: tablas armadas y oculto en pantalla')
        page.emulate_media(media='print'); page.wait_for_timeout(100)
        check(page.is_visible('#informe') and not page.is_visible('#app'), f'{label}: al imprimir solo se ve el informe')
        page.screenshot(path=str(SHOTS / f'informe-{w}-{theme}.png'), full_page=True)
        page.emulate_media(media='screen')
        page.click('#btn-privado'); page.wait_for_timeout(200)
        check('$ 400.000' in txt(page, '.hero') and get(page, 'meta')['privado'] is False, f'{label}: «Mostrar montos» vuelve todo')
        # simulador
        page.click('#app [data-act=analisis]'); page.wait_for_selector('.sheet [data-key=ritmo]')
        page.click('.sheet [data-key=ritmo] [data-act=simular]'); page.wait_for_selector('.sheet #sim-res')
        check('Sin cambios todavía' in txt(page, '.sheet #sim-res') and '$ 400.000' in txt(page, '.sheet #sim-res'), f'{label}: simulador abre con el ahorro de hoy')
        page.fill('.sheet [name=ing]', '10'); page.wait_for_timeout(100)
        check('$ 500.000' in txt(page, '.sheet #sim-res') and '$ 100.000 más por mes: $ 1.200.000 más en un año' in txt(page, '.sheet #sim-res'), f'{label}: aumento de ingresos ({txt(page, ".sheet #sim-res")!r})')
        page.fill('.sheet [name=nuevo]', '50000'); page.fill('.sheet [name=recorte]', '50'); page.wait_for_timeout(100)
        check('$ 550.000' in txt(page, '.sheet #sim-res'), f'{label}: gasto nuevo y recorte')
        page.fill('.sheet [name=ing]', '0'); page.fill('.sheet [name=nuevo]', '700000'); page.fill('.sheet [name=recorte]', ''); page.wait_for_timeout(100)
        check('−$ 300.000' in txt(page, '.sheet #sim-res') and '$ 700.000 menos por mes' in txt(page, '.sheet #sim-res'), f'{label}: ahorro negativo')
        page.fill('.sheet [name=recorte]', '150'); page.wait_for_timeout(100)
        check('Revisá recorte' in txt(page, '.sheet #sim-res'), f'{label}: error de rango')
        page.fill('.sheet [name=recorte]', ''); page.wait_for_timeout(300)
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en el simulador {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'simulador-{w}-{theme}.png'))
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
        # acerca de
        page.click('.appbar [data-act=menu]'); page.click('.sheet [data-run=acerca]'); page.wait_for_selector('.sheet .guia')
        a = txt(page, '.sheet')
        check(f"Versión {page.evaluate('VERSION')}" in a and 'Gonzalo Gabriel Pereira' in a and page.locator('.sheet .guia dt').count() == 6, f'{label}: Acerca de')
        page.wait_for_timeout(300); page.wait_for_function("getComputedStyle(document.getElementById('toast')).opacity === '0' || getComputedStyle(document.getElementById('toast')).opacity === '1'"); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Acerca de {malos[:3]}')
        page.click('.sheet [data-run=novedades]'); page.wait_for_selector('.sheet .nov')
        check('Versión 3.0' in page.inner_text('.sheet'), f'{label}: «Ver novedades» desde Acerca de')
        page.keyboard.press('Escape')
        check(get(page, 'config') == cfg0 and get(page, 'current') == cur0, f'{label}: nada de esto cambia los datos')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def parciales(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    def g(i, n, m, v): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': 'servicios', 'vence': v, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}
    gs = [g('ga', 'Colegio de prueba', 100000, 16), g('gb', 'Gas de prueba', 10000, 25), g('gc', 'Club de prueba', 5000, 28)]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 500000, 'nota': ''}], 'gastos': gs, 'presupuestos': {}},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'ga': {'real': '', 'pagado': False}, 'gb': {'real': '', 'pagado': False, 'pagos': 'roto'},
                        'gc': {'real': '', 'pagado': False, 'pagos': [{'monto': 0, 'fecha': 'x'}, {'id': 'p9', 'monto': 2000, 'fecha': 'mal'}]}},
                        'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [],
            'meta': {'schemaVersion': 4, 'appVersion': '3.0', 'vistoNovedades': ['3.1'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    st = lambda page, i: get(page, 'current')['gastos'][i]
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'parciales {w} {theme}'
        print(f'\n== Pagos parciales (v3.1) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        c = get(page, 'current')['gastos']
        check('pagos' not in c['gb'] and c['gc'].get('pagos') == [{'id': 'p9', 'monto': 2000, 'fecha': '2026-11-15'}], f'{label}: pagos inválidos se limpian {c["gb"]} {c["gc"]}')
        check(get(page, 'meta')['schemaVersion'] == page.evaluate('SCHEMA_VERSION'), f'{label}: sin cambio de esquema')
        check('Pagado $ 2.000' in txt(page, '.hero'), f'{label}: lo pagado en parte suma en el Resumen ({txt(page, ".hero .bar-cap")!r})')
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        check('Parcial · falta $ 3.000' in txt(page, '#app [data-key=g-gc]') and 'Parcial' not in txt(page, '#app [data-key=g-ga]'), f'{label}: etiqueta en la fila ({txt(page, "#app [data-key=g-gc]")!r})')
        page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #parc-bloque')
        check('¿Lo pagás en partes?' in txt(page, '.sheet #parc-bloque'), f'{label}: bloque en la hoja del gasto')
        page.click('.sheet #ir-parc'); page.wait_for_selector('.sheet [name=monto]')
        check(txt(page, '#sheet-title') == 'Pagos de Colegio de prueba' and 'Falta\n$ 100.000' in txt(page, '.sheet .parc-res'), f'{label}: hoja de pagos ({txt(page, ".sheet .parc-res")!r})')
        check(page.input_value('.sheet [name=fecha]') == '2026-11-15', f'{label}: fecha de hoy por defecto')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(150)
        check(page.get_attribute('.sheet [name=monto]', 'aria-invalid') == 'true' and 'pagos' not in st(page, 'ga'), f'{label}: sin monto no guarda')
        page.fill('.sheet [name=monto]', 'abc'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(150)
        check(page.get_attribute('.sheet [name=monto]', 'aria-invalid') == 'true' and 'pagos' not in st(page, 'ga'), f'{label}: con letras no guarda')
        page.wait_for_timeout(250); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja de pagos {malos[:3]}')
        page.fill('.sheet [name=monto]', '40.000'); page.fill('.sheet [name=fecha]', '2026-11-10'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        s = st(page, 'ga')
        check(not s['pagado'] and [(p['monto'], p['fecha']) for p in s['pagos']] == [(40000, '2026-11-10')], f'{label}: primer pago anotado {s}')
        check('Pago anotado · faltan $ 60.000' in txt(page, '#toast') and 'Parcial · falta $ 60.000' in txt(page, '#app [data-key=g-ga]'), f'{label}: toast y fila ({txt(page, "#toast")!r})')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check('pagos' not in st(page, 'ga'), f'{label}: Deshacer quita el pago')
        page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #ir-parc'); page.click('.sheet #ir-parc'); page.wait_for_selector('.sheet [name=monto]')
        page.fill('.sheet [name=monto]', '40000'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #ir-parc')
        check('1 pago: $ 40.000 de $ 100.000 · faltan $ 60.000' in txt(page, '.sheet #parc-bloque') and txt(page, '.sheet #ir-parc') == 'Ver pagos', f'{label}: el bloque resume ({txt(page, ".sheet #parc-bloque")!r})')
        page.click('.sheet #ir-parc'); page.wait_for_selector('.sheet .parc-list')
        page.screenshot(path=str(SHOTS / f'parciales-hoja-{w}-{theme}.png'))
        page.fill('.sheet [name=monto]', '70000'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(150)
        check('Es más de lo que falta ($ 60.000)' in txt(page, '.sheet') and txt(page, '.sheet button[type=submit]') == 'Guardar igual' and len(st(page, 'ga')['pagos']) == 1, f'{label}: aviso si supera lo que falta')
        page.fill('.sheet [name=monto]', '60000'); page.fill('.sheet [name=fecha]', '2026-11-14'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        s = st(page, 'ga')
        check(s['pagado'] and s['fechaPago'] == '2026-11-14' and len(s['pagos']) == 2, f'{label}: al completar se tilda solo con la fecha del último pago {s}')
        check('con este pago quedó pagado' in txt(page, '#toast') and page.get_attribute('#app [data-key=g-ga] .tag.ok', 'title') == 'Pagado el 14/11', f'{label}: toast y fila pagada')
        # quitar un pago desde la hoja → vuelve a pendiente, y Deshacer
        page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #ir-parc'); page.click('.sheet #ir-parc'); page.wait_for_selector('.sheet [data-quitar]')
        check(page.locator('.sheet [name=monto]').count() == 0 and page.locator('.sheet [data-quitar]').count() == 2, f'{label}: pagado: lista sin formulario')
        page.locator('.sheet [data-quitar]').nth(1).click(); page.wait_for_timeout(300)
        s = st(page, 'ga')
        check(not s['pagado'] and 'fechaPago' not in s and len(s['pagos']) == 1 and page.locator('.sheet [name=monto]').count() == 1, f'{label}: quitar vuelve a pendiente {s}')
        check('volvió a pendiente' in txt(page, '#toast'), f'{label}: lo avisa')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        s = st(page, 'ga')
        check(s['pagado'] and s['fechaPago'] == '2026-11-14' and len(s['pagos']) == 2 and page.locator('.sheet [data-quitar]').count() == 2, f'{label}: Deshacer el quitar {s}')
        page.keyboard.press('Escape'); page.wait_for_timeout(150)
        # aviso de vencimientos: monto pendiente
        page.click('#app .row-main[data-act=edit-gasto][data-id=gb]'); page.wait_for_selector('.sheet #ir-parc'); page.click('.sheet #ir-parc'); page.wait_for_selector('.sheet [name=monto]')
        page.fill('.sheet [name=monto]', '4000'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Gastos fijos {malos[:3]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'parciales-lista-{w}-{theme}.png'), full_page=True)
        page.reload(); page.wait_for_selector('.hero')
        check('Pagado $ 106.000' in txt(page, '.hero') and 'Pendiente $ 9.000' in txt(page, '.hero'), f'{label}: Resumen tras recargar ({txt(page, ".hero .bar-cap")!r})')
        check(st(page, 'gb')['pagos'][0]['monto'] == 4000, f'{label}: se recuerda al recargar')
        page.evaluate("ctx=>{}", None)
        av = page.locator('#aviso-vence')
        check(av.count() == 0 or '$ 100.000' not in txt(page, '#aviso-vence'), f'{label}: el aviso no cuenta lo pagado')
        page.evaluate("()=>{ current.gastos.ga.pagado=false; delete current.gastos.ga.fechaPago; current.gastos.ga.pagos=[{id:'x',monto:30000,fecha:'2026-11-01'}]; config.gastos[0].vence=16; render(); }")
        page.wait_for_timeout(150)
        check('$ 70.000' in txt(page, '#aviso-vence'), f'{label}: el aviso muestra lo que falta ({txt(page, "#aviso-vence")[:120]!r})')
        page.screenshot(path=str(SHOTS / f'parciales-resumen-{w}-{theme}.png'), full_page=True)
        # informe y mes nuevo
        check('Parcial: $ 30.000' in page.evaluate("informeHTML()").replace('\xa0', ' '), f'{label}: informe con lo parcial')
        page.evaluate("()=>saveAll()"); page.wait_for_timeout(100)
        page.click('[data-act=cerrar-mes] >> visible=true'); page.wait_for_selector('.sheet'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check(all('pagos' not in v for v in get(page, 'current')['gastos'].values()), f'{label}: el mes nuevo arranca sin pagos parciales')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

ADJ_READ = """(k) => new Promise(res => { const rq = indexedDB.open('control-mensual');
  rq.onsuccess = () => { const db = rq.result; try { const g = db.transaction('adj').objectStore('adj').get(k);
    g.onsuccess = () => { db.close(); const r = g.result; res(r ? {nombre: r.nombre, tipo: r.tipo, n: r.datos.byteLength, gasto: r.gasto} : null); }; }
    catch (e) { db.close(); res('error ' + e); } }; })"""

def comprobantes(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    def g(i, n, m, v, fr='mensual', mp=None): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': 'servicios', 'vence': v, 'nota': '', 'frecuencia': fr, 'mesPago': mp, 'debito': False}
    gs = [g('ga', 'Luz de prueba', 30000, 20), g('gb', 'Seguro de prueba', 90000, 5, 'anual', 2), g('gc', 'Agua de prueba', 8000, 25)]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 500000, 'nota': ''}], 'gastos': gs, 'presupuestos': {}},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'ga': {'real': '', 'pagado': False, 'adj': [{'nombre': 'sin id'}]}, 'gb': {'real': '', 'pagado': False},
                        'gc': {'real': '', 'pagado': False, 'adj': [{'id': 'zz', 'nombre': 'viejo.pdf', 'tipo': 'application/pdf', 'tam': 2048, 'fecha': 'mal'}]}},
                        'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [],
            'meta': {'schemaVersion': 4, 'appVersion': '3.1', 'vistoNovedades': ['3.2'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    st = lambda page, i: get(page, 'current')['gastos'][i]
    PDF = {'name': 'factura-prueba.pdf', 'mimeType': 'application/pdf', 'buffer': b'%PDF-1.4\n% archivo inventado para pruebas\n' * 40}
    PNG = {'name': 'foto-ticket.png', 'mimeType': 'image/png', 'buffer': bytes.fromhex('89504e470d0a1a0a0000000d4948445200000001000000010806000000') + b'\0' * 3000}
    # base interna de la v3.1 (versión 1, solo 'kv') con los datos y localStorage vacío: se abre, se migra a v2 y no se pierde nada
    print('\n== Comprobantes (v3.2): base interna v1 → v2')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    page.evaluate("""() => new Promise(res => { const datos = {}; for (const k of ['config','current','history','meta']) datos[k] = localStorage.getItem('control-mensual:' + k);
      datos.rev = String(Date.now()); try { store.idb.close(); } catch (e) {}
      const d = indexedDB.deleteDatabase('control-mensual'); d.onsuccess = d.onerror = d.onblocked = () => {
        const rq = indexedDB.open('control-mensual', 1); rq.onupgradeneeded = () => rq.result.createObjectStore('kv');
        rq.onsuccess = () => { const db = rq.result, tx = db.transaction('kv', 'readwrite'); for (const [k, v] of Object.entries(datos)) tx.objectStore('kv').put(v, k);
          tx.oncomplete = () => { db.close(); localStorage.clear(); res(true); }; }; }; })""")
    page.reload(); page.wait_for_selector('.hero')
    info = page.evaluate("({v: store.idb && store.idb.version, s: store.idb && [...store.idb.objectStoreNames]})")
    check(info['v'] == 2 and sorted(info['s']) == ['adj', 'kv'], f'base interna pasa a v2 con el almacén adj {info}')
    check([x['id'] for x in get(page, 'config')['gastos']] == ['ga', 'gb', 'gc'] and get(page, 'current')['mesLabel'] == 'Noviembre 2026', 'los datos de la base v1 se recuperan completos')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'comprobantes {w} {theme}'
        print(f'\n== Comprobantes (v3.2) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        c = get(page, 'current')['gastos']
        check('adj' not in c['ga'] and c['gc'].get('adj') == [{'id': 'zz', 'nombre': 'viejo.pdf', 'tipo': 'application/pdf', 'tam': 2048, 'fecha': '2026-11-15'}], f'{label}: referencias inválidas se limpian {c["ga"]} {c["gc"]}')
        check(get(page, 'meta')['schemaVersion'] == page.evaluate('SCHEMA_VERSION'), f'{label}: sin cambio de esquema')
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        check(txt(page, '#app [data-key=g-gc] .row-meta').find('Comprobantes: 1') >= 0 or page.locator('#app [data-key=g-gc] .tag[title="Con comprobante"]').count() == 1, f'{label}: clip en la fila con comprobante')
        page.click('#app .row-main[data-act=edit-gasto][data-id=gb]'); page.wait_for_selector('.sheet')
        check(page.locator('.sheet #adj-bloque').count() == 0, f'{label}: sin bloque si el gasto no toca este mes')
        page.keyboard.press('Escape'); page.wait_for_timeout(100)
        # archivo que no está en este dispositivo
        page.click('#app .row-main[data-act=edit-gasto][data-id=gc]'); page.wait_for_selector('.sheet [data-adj-ver]')
        page.click('.sheet [data-adj-ver]'); page.wait_for_timeout(200)
        check('no está en este dispositivo' in txt(page, '.sheet #adj-msg'), f'{label}: avisa si el archivo no está ({txt(page, ".sheet #adj-msg")!r})')
        page.keyboard.press('Escape'); page.wait_for_timeout(100)
        page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #adj-bloque')
        check('Adjuntar comprobante' in txt(page, '.sheet #adj-bloque') and page.locator('.sheet .adj-list').count() == 0, f'{label}: bloque vacío con «Adjuntar comprobante»')
        page.set_input_files('.sheet #adj-file', files=[{'name': 'notas.txt', 'mimeType': 'text/plain', 'buffer': b'hola'}]); page.wait_for_timeout(200)
        check('Elegí una foto o un PDF' in txt(page, '.sheet #adj-msg') and 'adj' not in st(page, 'ga'), f'{label}: rechaza otro tipo de archivo')
        if w == 390:
            page.set_input_files('.sheet #adj-file', files=[{'name': 'enorme.pdf', 'mimeType': 'application/pdf', 'buffer': b'0' * (16 * 1024 * 1024)}]); page.wait_for_timeout(300)
            check('el máximo es 15,0 MB' in txt(page, '.sheet #adj-msg') and 'adj' not in st(page, 'ga'), f'{label}: rechaza más de 15 MB ({txt(page, ".sheet #adj-msg")!r})')
        page.set_input_files('.sheet #adj-file', files=[PDF]); page.wait_for_timeout(400)
        a = st(page, 'ga').get('adj', [])
        check(len(a) == 1 and a[0]['nombre'] == 'factura-prueba.pdf' and a[0]['tipo'] == 'application/pdf' and a[0]['tam'] == len(PDF['buffer']) and a[0]['fecha'] == '2026-11-15', f'{label}: referencia guardada {a}')
        r = page.evaluate(ADJ_READ, a[0]['id']) if a else None
        check(r == {'nombre': 'factura-prueba.pdf', 'tipo': 'application/pdf', 'n': len(PDF['buffer']), 'gasto': 'ga'}, f'{label}: el archivo está en IndexedDB {r}')
        check('Comprobante adjuntado' in txt(page, '#toast') and 'factura-prueba.pdf' in txt(page, '.sheet .adj-list') and 'PDF · 2 KB · 15/11' in txt(page, '.sheet .adj-list'), f'{label}: lista y aviso ({txt(page, ".sheet .adj-list")!r})')
        check(page.evaluate("document.activeElement && document.activeElement.dataset.adjVer") == a[0]['id'], f'{label}: el foco queda en «Ver» del nuevo')
        page.click('#toast-undo'); page.wait_for_timeout(400)
        check('adj' not in st(page, 'ga') and page.evaluate(ADJ_READ, a[0]['id']) is None and page.locator('.sheet .adj-list').count() == 0, f'{label}: Deshacer el adjunto lo quita y borra el archivo')
        page.set_input_files('.sheet #adj-file', files=[PDF]); page.wait_for_timeout(400)
        page.set_input_files('.sheet #adj-file', files=[PNG]); page.wait_for_timeout(400)
        a = st(page, 'ga')['adj']
        check([x['nombre'] for x in a] == ['factura-prueba.pdf', 'foto-ticket.png'] and 'Imagen · 3 KB' in txt(page, '.sheet .adj-list') and 'Adjuntar otro' in txt(page, '.sheet .adj-add'), f'{label}: dos comprobantes')
        # visor dentro de la app (v3.3): PDF con descarga ordenada y «Abrir»; foto con zoom; «Volver» a la hoja del gasto
        page.click(f'.sheet [data-adj-ver="{a[0]["id"]}"]'); page.wait_for_selector('.sheet .vis')
        check(txt(page, '#sheet-title') == 'Comprobante de Luz de prueba' and (page.get_attribute('.sheet .vis-pdf', 'src') or '').startswith('blob:'), f'{label}: visor del PDF dentro de la app')
        with page.expect_download() as dl:
            page.click('.sheet .actions button:has-text("Descargar")')
        check(dl.value.suggested_filename == '2026-11 Luz de prueba.pdf', f'{label}: descarga con nombre ordenado ({dl.value.suggested_filename})')
        with page.expect_popup() as pop:
            page.click('.sheet .actions button:has-text("Abrir")')
        check(pop.value.url.startswith('blob:') and page.locator('.sheet .vis').count() == 1, f'{label}: «Abrir» lo abre en otra pestaña y el visor sigue'); pop.value.close()
        page.click('.sheet .actions button:has-text("Volver")'); page.wait_for_selector('.sheet #adj-bloque')
        page.click(f'.sheet [data-adj-ver="{a[1]["id"]}"]'); page.wait_for_selector('.sheet #vis-foto')
        check(page.inner_text('.sheet #vis-z') == '100 %' and page.is_disabled('.sheet [data-z="-1"]'), f'{label}: foto al 100 %')
        page.click('.sheet [data-z="1"]'); page.click('.sheet [data-z="1"]')
        check(page.inner_text('.sheet #vis-z') == '200 %' and page.evaluate("document.querySelector('#vis-foto').style.width") == '200%', f'{label}: zoom con +')
        page.click('.sheet .actions button:has-text("Volver")'); page.wait_for_selector('.sheet #adj-bloque')
        page.mouse.move(5, 5); page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS)  # sin el puntero encima del «Deshacer» del aviso
        check(not malos, f'{label}: contraste AA en la hoja con comprobantes {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'comprobantes-hoja-{w}-{theme}.png'))
        page.click(f'.sheet [data-adj-quitar="{a[0]["id"]}"]'); page.wait_for_timeout(300)
        check([x['nombre'] for x in st(page, 'ga')['adj']] == ['foto-ticket.png'] and 'Comprobante quitado' in txt(page, '#toast'), f'{label}: Quitar')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check([x['nombre'] for x in st(page, 'ga')['adj']] == ['factura-prueba.pdf', 'foto-ticket.png'] and page.locator('.sheet .adj-list li').count() == 2, f'{label}: Deshacer el quitar (vuelve a su lugar)')
        if w == 390:
            page.click(f'.sheet [data-adj-quitar="{a[1]["id"]}"]'); page.wait_for_timeout(300)
            check(page.evaluate(ADJ_READ, a[1]['id']) is not None, f'{label}: el archivo sigue mientras se puede deshacer')
            page.wait_for_timeout(8200)
            check(page.evaluate(ADJ_READ, a[1]['id']) is None and page.evaluate(ADJ_READ, a[0]['id']) is not None, f'{label}: al vencer el Deshacer se borra solo el archivo quitado')
            page.set_input_files('.sheet #adj-file', files=[PNG]); page.wait_for_timeout(400)
        page.keyboard.press('Escape'); page.wait_for_timeout(150)
        check(page.get_attribute('#app [data-key=g-ga] .tag[title="2 comprobantes"]', 'title') == '2 comprobantes', f'{label}: la fila muestra el clip con 2')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Gastos fijos {malos[:3]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'comprobantes-lista-{w}-{theme}.png'), full_page=True)
        page.reload(); page.wait_for_selector('.hero')
        ids = [x['id'] for x in st(page, 'ga')['adj']]
        check(len(ids) == 2 and all(page.evaluate(ADJ_READ, i) for i in ids), f'{label}: se recuerda al recargar')
        page.click('[data-act=cerrar-mes] >> visible=true'); page.wait_for_selector('.sheet'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
        h0 = get(page, 'history')[0]['detalle'].get('adjuntos', {})
        check(set(h0) == {'ga', 'gc'} and h0['ga']['nombre'] == 'Luz de prueba' and [x['id'] for x in h0['ga']['l']] == ids, f'{label}: al cerrar el mes quedan en el historial {list(h0)}')
        check(all('adj' not in v for v in get(page, 'current')['gastos'].values()) and page.evaluate(ADJ_READ, ids[0]) is not None, f'{label}: mes nuevo sin adjuntos y el archivo se conserva')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    print('\n== Comprobantes sin IndexedDB')
    ctx = b.new_context(viewport={'width': 390, 'height': 844})
    ctx.add_init_script("Object.defineProperty(window, 'indexedDB', {get(){ return undefined; }})")
    ctx.add_init_script('window.CM_MAS_ABIERTO = true')
    page = ctx.new_page(); errs = []; page.on('pageerror', lambda e: errs.append(str(e)))
    page.goto(URL); page.wait_for_selector('.hero')
    page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
    page.locator('#app .row-main[data-act=edit-gasto]').first.click(); page.wait_for_selector('.sheet #adj-bloque')
    check('no deja guardar archivos' in page.inner_text('.sheet #adj-bloque') and page.locator('.sheet #adj-file').count() == 0, 'sin IndexedDB lo explica y no ofrece adjuntar')
    check(not errs, f'sin errores {errs}'); ctx.close()

def ahorro(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    gs = [{'id': 'ga', 'nombre': 'Alquiler de prueba', 'estimado': 300000, 'categoria': 'hogar', 'vence': 10, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 1000000, 'nota': ''}], 'gastos': gs, 'presupuestos': {}},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'ga': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}},
                        'movimientos': [{'id': 'm1', 'desc': 'Súper', 'monto': 100000, 'categoria': 'comida', 'fecha': '2026-11-05', 'ts': 1}],
                        'ahorro': 'roto', 'traes': {'monto': 'x'}},
            'history': [{'mesLabel': 'Octubre 2026', 'ingresos': 900000, 'gastos': 700000, 'ahorro': 200000, 'guardado': '2026-11-01', 'monedas': [{'id': 'h1', 'moneda': 'USD', 'cantidad': 100, 'cotizacion': 1000, 'fecha': '2026-10-20', 'nota': ''}]}],
            'meta': {'schemaVersion': 4, 'appVersion': '3.2', 'vistoNovedades': ['3.3'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'ahorro {w} {theme}'
        print(f'\n== Ahorro real, moneda y saldo (v3.3) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        c = get(page, 'current')
        check('ahorro' not in c and 'traes' not in c, f'{label}: datos inválidos de ahorro se limpian')
        check(page.locator('.appbar .logo svg').count() == 1 and '$' not in page.inner_text('.appbar .logo'), f'{label}: logo nuevo (sin el signo $)')
        check('dinero disponible' in txt(page, '.hero-main').lower() and 'al final del mes te quedarían' in txt(page, '.hero-main').lower(), f'{label}: arranca con el dinero disponible (v3.4)')
        # recuadros que llevan a cada sección
        page.click('.hero [data-act=ir][data-f=fijos]'); page.wait_for_timeout(200)
        check(page.get_attribute('.nav [data-tab=fijos]', 'aria-current') == 'page' and page.locator('#app [data-key=g-ga]').count() == 1, f'{label}: «Gastos fijos» lleva a la lista')
        page.click('.hero [data-act=ir][data-f=movimientos]'); page.wait_for_timeout(200)
        check(page.get_attribute('.nav [data-tab=movimientos]', 'aria-current') == 'page', f'{label}: «Variables» lleva a Movimientos')
        page.click('.hero [data-act=ir][data-f=ingresos]'); page.wait_for_timeout(600)
        check(page.get_attribute('.nav [data-tab=resumen]', 'aria-current') == 'page' and page.evaluate("document.activeElement.dataset.act") == 'add-ingreso', f'{label}: «Ingresos» lleva a la tarjeta de ingresos')
        # hoja de ahorro
        page.click('.hero [data-act=ahorro]'); page.wait_for_selector('.sheet [name=real]')
        check('$ 600.000' in txt(page, '.sheet .summary-box') and 'USD 100' in txt(page, '.sheet .ah-tot'), f'{label}: hoja con el proyectado y el total de meses anteriores')
        page.fill('.sheet [name=real]', 'abc'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(150)
        check(page.get_attribute('.sheet [name=real]', 'aria-invalid') == 'true' and 'ahorro' not in get(page, 'current'), f'{label}: con letras no guarda')
        page.fill('.sheet [name=real]', '550.000'); page.fill('.sheet [name=nota]', 'nota inventada')
        page.click('.sheet #ir-moneda'); page.wait_for_selector('.sheet [name=cantidad]')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(150)
        check(page.get_attribute('.sheet [name=cantidad]', 'aria-invalid') == 'true', f'{label}: moneda sin cantidad no guarda')
        page.fill('.sheet [name=cantidad]', '200'); page.fill('.sheet [name=cotizacion]', '1.500'); page.wait_for_timeout(100)
        check('$ 300.000' in txt(page, '.sheet #mon-prev'), f'{label}: vista previa en pesos')
        page.click('.sheet button[type=submit]'); page.wait_for_selector('.sheet #ir-moneda')
        check(page.input_value('.sheet [name=real]') == '550.000' and page.input_value('.sheet [name=nota]') == 'nota inventada', f'{label}: lo escrito se conserva al volver')
        check('USD 200' in txt(page, '.sheet .ah-list') and 'USD 300' in txt(page, '.sheet .ah-tot') and '$ 250.000' in txt(page, '.sheet #ah-pasa'), f'{label}: compra listada, total y lo que pasa ({txt(page, ".sheet #ah-pasa")!r})')
        page.mouse.move(5, 5); page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja de ahorro {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'ahorro-hoja-{w}-{theme}.png'))
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        a = get(page, 'current')['ahorro']
        check(a['real'] == 550000 and a['nota'] == 'nota inventada' and [(m['moneda'], m['cantidad'], m['cotizacion']) for m in a['monedas']] == [('USD', 200, 1500)], f'{label}: guardado {a}')
        check('ahorro real' in txt(page, '.hero-main').lower() and '$ 550.000' in txt(page, '.hero-main') and 'Proyectado $ 600.000' in txt(page, '.hero-main') and 'USD 200' in txt(page, '.hero-main'), f'{label}: arriba se ve el real ({txt(page, ".hero-main")!r})')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check(get(page, 'current')['ahorro'].get('real') == '' , f'{label}: Deshacer vuelve al proyectado')
        page.click('.hero [data-act=ahorro]'); page.wait_for_selector('.sheet [name=real]')
        page.fill('.sheet [name=real]', '−20.000'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check(get(page, 'current')['ahorro']['real'] == -20000 and 'neg' in page.get_attribute('.hero-num', 'class'), f'{label}: ahorro negativo con signo menos')
        page.click('.hero [data-act=ahorro]'); page.wait_for_selector('.sheet [data-quitar-mon]')
        page.click('.sheet [data-quitar-mon]'); page.wait_for_timeout(300)
        check(get(page, 'current')['ahorro'].get('monedas') == [] and page.locator('.sheet [data-quitar-mon]').count() == 0, f'{label}: quitar la compra')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check(len(get(page, 'current')['ahorro']['monedas']) == 1, f'{label}: Deshacer la compra quitada')
        page.fill('.sheet [name=real]', '550000'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'ahorro-resumen-{w}-{theme}.png'))
        page.reload(); page.wait_for_selector('.hero')
        check('$ 550.000' in txt(page, '.hero-main'), f'{label}: se recuerda al recargar')
        # cierre: el real y el saldo pasan
        page.click('[data-act=cerrar-mes] >> visible=true'); page.wait_for_selector('.sheet [name=pasar]')
        check(page.input_value('.sheet [name=real]') == '550.000' and '$ 250.000' in txt(page, '.sheet #cierre-pasa-d'), f'{label}: el cierre muestra el saldo ({txt(page, ".sheet #cierre-pasa-d")!r})')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
        h0 = get(page, 'history')[0]; c = get(page, 'current')
        check(h0['ahorro'] == 550000 and h0['ahorroProyectado'] == 600000 and h0['ahorroReal'] == 550000 and h0['pasa'] == 250000 and h0['monedas'][0]['cantidad'] == 200, f'{label}: historial con real, moneda y saldo {h0}')
        check(c['mesLabel'] == 'Diciembre 2026' and c['traes'] == {'monto': 250000, 'de': 'Noviembre 2026'} and 'ahorro' not in c, f'{label}: el mes nuevo trae el saldo {c.get("traes")}')
        check('incluye $ 250.000 de noviembre' in txt(page, '.hero-main').lower(), f'{label}: (v4.0) «Incluye … de noviembre» arriba ({txt(page, ".hero-main")!r})')
        check(page.evaluate("totals().traes") == 250000 and page.evaluate("totals().ahorro") == 700000, f'{label}: el saldo no se mezcla con el ahorro del mes')
        page.click('.nav [data-tab=historial]'); page.wait_for_timeout(200)
        check('USD 300' in txt(page, '#app'), f'{label}: historial con la moneda total')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en el historial {malos[:3]}')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    # sin pasar el saldo
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    page.click('[data-act=cerrar-mes] >> visible=true'); page.wait_for_selector('.sheet [name=pasar]')
    page.uncheck('.sheet [name=pasar]'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
    check('traes' not in get(page, 'current') and get(page, 'history')[0]['ahorro'] == 600000 and 'pasa' not in get(page, 'history')[0], 'sin tildar «Pasar el saldo» no se arrastra y el historial usa el proyectado')
    check(not errs, f'sin errores {errs}'); ctx.close()
    # compresión de fotos (v3.3)
    print('\n== Compresión de fotos (v3.3)')
    import io, random
    from PIL import Image
    im = Image.effect_noise((2400, 1600), 60).convert('RGB'); buf = io.BytesIO(); im.save(buf, 'PNG'); big = buf.getvalue()
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
    page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #adj-file')
    page.set_input_files('.sheet #adj-file', files=[{'name': 'foto-grande.png', 'mimeType': 'image/png', 'buffer': big}]); page.wait_for_selector('.sheet .adj-list', timeout=15000); page.wait_for_timeout(300)
    a = get(page, 'current')['gastos']['ga']['adj'][0]
    check(a['tipo'] == 'image/jpeg' and a['nombre'] == 'foto-grande.jpg' and a['tam'] < len(big) / 2, f'foto comprimida a JPEG ({len(big)} → {a["tam"]} bytes)')
    check('se achicó' in page.inner_text('.sheet #adj-msg'), 'avisa que se achicó')
    dims = page.evaluate("(async()=>{ const r=await adjGet('%s'); const b=await createImageBitmap(new Blob([r.datos],{type:r.tipo})); return [b.width,b.height]; })()" % a['id'])
    check(dims == [1800, 1200], f'lado mayor 1800 px {dims}')
    check(not errs, f'sin errores {errs}'); ctx.close()

def archivo(b):
    """(v3.6) Archivo de comprobantes: mes en curso + meses cerrados, por servicio, año y mes; buscador, año, ver, descargar."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def g(i, n, m, v): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': 'servicios', 'vence': v, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}
    def a(i, n, f, t='application/pdf', tam=3072): return {'id': i, 'nombre': n, 'tipo': t, 'tam': tam, 'fecha': f}
    def h(mes, adj): return {'mesLabel': mes, 'ingresos': 500000, 'gastos': 300000, 'ahorro': 200000, 'guardado': '2026-11-01T10:00:00.000Z', 'detalle': {'porCat': {}, 'reales': {}, 'adjuntos': adj}}
    gs = [g('ga', 'Luz de prueba', 30000, 20), g('gc', 'Agua de prueba', 8000, 25)]
    hist = [h('Octubre 2026', {'ga': {'nombre': 'Luz de prueba', 'l': [a('h1', 'luz-oct.pdf', '2026-10-10')]}, 'gx': {'nombre': 'Gas viejo', 'l': [a('h2', 'gas-oct.png', '2026-10-12', 'image/png')]}}),
            h('Diciembre 2025', {'ga': {'nombre': 'Luz de prueba', 'l': [a('h3', 'luz-dic.pdf', '2025-12-09')]}})]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 500000, 'nota': ''}], 'gastos': gs, 'presupuestos': {}},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'ga': {'real': '', 'pagado': False, 'adj': [a('c1', 'luz-nov.pdf', '2026-11-08')]}, 'gc': {'real': '', 'pagado': False}},
                        'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': hist,
            'meta': {'schemaVersion': 4, 'appVersion': '3.6', 'vistoNovedades': ['3.6'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    PUT = """async ids => { for (const [id, nombre, gasto] of ids) await adjPut(id, {nombre, tipo:'application/pdf', datos:new TextEncoder().encode('%PDF-1.4\\n% inventado ' + id + '\\n'.repeat(30)).buffer, gasto, mes:'', fecha:'2026-11-08'}); return true; }"""
    for w, hh, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'archivo {w} {theme}'
        print(f'\n== Archivo de comprobantes (v3.6) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed, fecha=F)
        page.evaluate(PUT, [['c1', 'luz-nov.pdf', 'ga'], ['h1', 'luz-oct.pdf', 'ga'], ['h3', 'luz-dic.pdf', 'ga']])
        antes = [get(page, k) for k in ('config', 'current', 'history')]
        check(page.evaluate("archivoAdj().length") == 4, f'{label}: junta 4 comprobantes (mes + historial)')
        # acceso desde Gastos fijos
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        check('Archivo de comprobantes 4' in txt(page, '#app [data-act=comprobantes]'), f'{label}: enlace en Gastos fijos con la cantidad')
        page.click('#app [data-act=comprobantes]'); page.wait_for_selector('.sheet #arch-lista .arch-g')
        check(txt(page, '#sheet-title') == 'Archivo de comprobantes', f'{label}: abre la hoja desde Gastos fijos')
        grupos = page.eval_on_selector_all('.sheet .arch-g h4', 'l => l.map(x => x.firstChild.textContent)')
        check(grupos == ['Gas viejo', 'Luz de prueba'], f'{label}: agrupado por servicio en orden alfabético {grupos}')
        luz = page.eval_on_selector_all('.sheet .arch-g:nth-of-type(2) li', 'l => l.map(x => x.innerText.split("\\n")[0].trim())')
        check(luz == ['2026', 'Noviembre 2026 Este mes', 'Octubre 2026', '2025', 'Diciembre 2025'], f'{label}: año y mes de más nuevo a más viejo {luz}')
        check('4 comprobantes' in txt(page, '.sheet .sheet-note'), f'{label}: total arriba')
        falta = page.locator('.sheet [data-arch=h2]')
        check('No está en este dispositivo' in falta.inner_text() and falta.locator('[data-arch-ver]').count() == 0, f'{label}: el que no está en el dispositivo lo dice y no ofrece Ver')
        # buscador
        def buscar(q):
            page.fill('.sheet #arch-q', q); page.wait_for_timeout(80)
            return page.eval_on_selector_all('.sheet .arch-f', 'l => l.map(x => x.dataset.arch)')
        check(sorted(buscar('octubre')) == ['h1', 'h2'], f'{label}: buscar «octubre»')
        check(buscar('luz 2025') == ['h3'], f'{label}: buscar «luz 2025» (varias palabras)')
        check(buscar('LUZ-NOV') == ['c1'], f'{label}: busca por nombre de archivo sin mayúsculas')
        check(sorted(buscar('foto')) == ['h2'], f'{label}: buscar por tipo («foto»)')
        check(buscar('zzz') == [] and 'Sin resultados' in txt(page, '.sheet #arch-res') and 'No hay comprobantes que coincidan' in txt(page, '.sheet #arch-lista'), f'{label}: sin resultados')
        check(page.evaluate("document.activeElement.id") == 'arch-q', f'{label}: el foco queda en el buscador')
        buscar('')
        page.select_option('.sheet #arch-anio', '2025'); page.wait_for_timeout(80)
        check(page.eval_on_selector_all('.sheet .arch-f', 'l => l.map(x => x.dataset.arch)') == ['h3'] and '1 de 4' in txt(page, '.sheet #arch-res'), f'{label}: filtro por año')
        page.select_option('.sheet #arch-anio', ''); page.wait_for_timeout(80)
        no_hscroll(page, w, label)
        page.wait_for_timeout(350); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en el archivo {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'archivo-{w}-{theme}.png'))
        # descargar directo
        with page.expect_download() as d:
            page.click('.sheet [data-arch-bajar=h3]')
        check(d.value.suggested_filename == '2025-12 Luz de prueba.pdf', f'{label}: descarga con el mes del comprobante ({d.value.suggested_filename})')
        # ver dentro de la app y volver
        page.click('.sheet [data-arch-ver=h1]'); page.wait_for_selector('.sheet .vis')
        check(txt(page, '#sheet-title') == 'Comprobante de Luz de prueba' and 'Octubre 2026' in txt(page, '.sheet .vis-meta'), f'{label}: visor con servicio y mes')
        with page.expect_download() as d:
            page.click('.sheet .actions button:has-text("Descargar")')
        check(d.value.suggested_filename == '2026-10 Luz de prueba.pdf', f'{label}: el visor descarga con el mes del historial ({d.value.suggested_filename})')
        page.screenshot(path=str(SHOTS / f'archivo-visor-{w}-{theme}.png'))
        page.click('.sheet .actions button:has-text("Volver")'); page.wait_for_selector('.sheet #arch-lista .arch-g'); page.wait_for_timeout(150)
        check(txt(page, '#sheet-title') == 'Archivo de comprobantes' and page.evaluate("document.activeElement.dataset.archVer") == 'h1', f'{label}: «Volver» regresa al archivo con el foco en el mismo')
        page.keyboard.press('Escape'); page.wait_for_timeout(100)
        check(page.locator('.sheet').count() == 0, f'{label}: Escape cierra')
        # desde el menú
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet')
        check('4 guardados' in txt(page, '[data-run=comprobantes]'), f'{label}: opción en el menú con la cantidad')
        page.click('[data-run=comprobantes]'); page.wait_for_selector('.sheet #arch-lista .arch-g')
        check(page.locator('.sheet .arch-f').count() == 4, f'{label}: abre desde el menú')
        page.keyboard.press('Escape')
        check([get(page, k) for k in ('config', 'current', 'history')] == antes, f'{label}: no cambia ningún dato')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    # sin comprobantes
    vacio = {**seed, 'current': {**seed['current'], 'gastos': {'ga': {'real': '', 'pagado': False}, 'gc': {'real': '', 'pagado': False}}}, 'history': []}
    ctx, page, errs = new_page(b, 390, 844, seed=vacio, fecha=F)
    page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
    check(page.locator('#app [data-act=comprobantes]').count() == 0, 'sin comprobantes no hay enlace en Gastos fijos')
    page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet')
    check('Fotos y PDF' in page.inner_text('[data-run=comprobantes]'), 'menú sin comprobantes')
    page.click('[data-run=comprobantes]'); page.wait_for_selector('.sheet .arch-vacio')
    check('Todavía no hay comprobantes' in page.inner_text('.sheet'), 'estado vacío con indicación')
    page.screenshot(path=str(SHOTS / 'archivo-vacio.png'))
    check(not errs, f'sin errores {errs}'); ctx.close()

def resumen37(b):
    """(v3.7) botones + al pie de Ingresos y Gastos; «Lo que vino este mes» con desglose por cuenta y PDF en la app (nube simulada)."""
    def g(i, n, m, v): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': 'tarjeta', 'vence': v, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}
    gs = [g('t1', 'Mastercard Banco Nación', 400000, 2), g('t2', 'Visa Banco Nación', 300000, 2), g('t3', 'Mastercard Banco Ciudad', 200000, 3)]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs, 'presupuestos': {}, 'ajusteDic26': 'si'},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {x['id']: {'real': '', 'pagado': False} for x in gs}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [], 'meta': {'schemaVersion': 4, 'appVersion': '3.7', 'vistoNovedades': ['3.7'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1796000000000, 'base': 0, 'pospuesto': None}}}
    docs = [{'id': 'd1', 'mes': '2026-12', 'clave': 'mc-nacion', 'concepto': 'Mastercard Banco Nación', 'cuenta': 'Banco Nación', 'pesos': 100000, 'usd': 10, 'percepcion': 3000, 'vence': '2026-12-02', 'pdf': {'id': 'abc123', 'nombre': 'prueba.pdf'}, 'fuente': 'Dato inventado.'},
            {'id': 'd2', 'mes': '2026-12', 'clave': 'visa-nacion', 'concepto': 'Visa Banco Nación', 'cuenta': 'Banco Nación', 'pesos': 50000, 'usd': 0, 'percepcion': 0, 'vence': '2026-12-02', 'pdf': {'id': 'def456', 'nombre': 'prueba2.pdf'}},
            {'id': 'd3', 'mes': '2026-12', 'clave': 'mc-ciudad', 'concepto': 'Mastercard Banco Ciudad', 'cuenta': 'Banco Ciudad', 'pesos': 20000, 'usd': 0, 'percepcion': 0, 'vence': '2026-12-03', 'pdf': {'url': 'https://example.com/r', 'nombre': 'sitio'}}]
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'resumen 3.7 {w} {theme}'
        print(f'\n== {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha='2026-12-01T10:00:00')
        for act, t0 in [('add-ingreso', 'Agregar ingreso'), ('mas-gasto', 'Agregar gasto')]:
            bt = page.locator(f'#app .card-pie [data-act={act}]')
            check(bt.count() == 1 and t0 in bt.inner_text() and bt.locator('svg path').count() == 1, f'{label}: «{t0}» al pie con el +')
            box = bt.bounding_box(); card = page.locator(f'#app .card:has(.card-pie [data-act={act}])').bounding_box()
            check(box['x'] + box['width'] > card['x'] + card['width'] - 40 and box['y'] > card['y'] + card['height'] - 80, f'{label}: «{t0}» abajo a la derecha')
            check(page.locator(f'#app .card-h [data-act={act}]').count() == 0, f'{label}: ya no está el cuadrado de arriba ({act})')
        page.click('#app .card-pie [data-act=add-ingreso]'); page.wait_for_selector('.sheet'); check('ingreso' in txt(page, '#sheet-title').lower(), f'{label}: abre la hoja de ingreso'); page.keyboard.press('Escape')
        page.evaluate("d=>{NUBE.est='ok';NUBE.docsListos=true;NUBE.docs=d;render();}", docs); page.wait_for_timeout(200)
        cu = txt(page, '#docs-card .doc-cu')
        check('Banco Nación' in cu and '$ 147.000,00' in cu and 'U$S 10,00' in cu and '$ 3.000,00' in cu, f'{label}: cuánto dejar en Banco Nación (pesos, dólares y percepción) {cu!r}')
        check('Banco Ciudad' in cu and '$ 20.000,00' in cu and '$ 167.000,00' in txt(page, '#docs-card .cu-tot'), f'{label}: Banco Ciudad y total')
        r1 = txt(page, '#docs-card [data-key=doc-d1]')
        check(all(x in r1 for x in ['Total en pesos del resumen', '$ 100.000,00', 'En dólares', 'Percepción a descontar', '− $ 3.000,00', 'A pagar en pesos', '$ 97.000,00']), f'{label}: desglose del resumen {r1!r}')
        check(page.locator('#docs-card a.doc-pdf[href="https://example.com/r"][target=_blank]').count() == 1, f'{label}: el de Banco Ciudad abre en el banco')
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA {malos[:3]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'resumen37-{w}-{theme}.png'), full_page=True)
        page.click('#docs-card [data-doc-pdf=d1]'); page.wait_for_selector('.sheet .vis-pdf')
        check(txt(page, '#sheet-title') == 'Mastercard Banco Nación' and page.locator('.sheet .actions button:has-text("Descargar")').count() == 1, f'{label}: «Ver PDF» abre el visor')
        page.keyboard.press('Escape')
        page.click('#docs-card [data-act=doc-archivo]'); page.wait_for_selector('.sheet [data-doc-pdf=d2]'); page.click('.sheet [data-doc-pdf=d2]'); page.wait_for_selector('.sheet .vis-pdf')
        check(txt(page, '#sheet-title') == 'Visa Banco Nación', f'{label}: el PDF también se abre desde el Archivo')
        page.keyboard.press('Escape')
        errs[:] = [e for e in errs if '_blob' not in e and 'ERR_FAILED' not in e and 'ERR_FILE_NOT_FOUND' not in e]
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def factura(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    def g(i, n, m, v, **kw): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': 'servicios', 'vence': v, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False, **kw}
    gs = [g('ga', 'Luz de prueba', 40000, 10, unidad='yardas', cliente={'x': 1}), g('gb', 'Agua de prueba', 9000, ''), g('gc', 'Seguro de prueba', 60000, 5, frecuencia='anual', mesPago=2)]
    hh = {'mesLabel': 'Octubre 2026', 'ingresos': 500000, 'gastos': 100000, 'ahorro': 400000, 'guardado': '2026-11-01T10:00:00.000Z',
          'detalle': {'porCat': {}, 'reales': {}, 'facturas': {'ga': {'nombre': 'Luz de prueba', 'unidad': 'kWh', 'desde': '2026-09-01', 'hasta': '2026-09-30', 'consumo': 230, 'monto': 38000}}}}
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 500000, 'nota': ''}], 'gastos': gs, 'presupuestos': {}},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'ga': {'real': 41000, 'pagado': False, 'fact': {'desde': 'mal', 'consumo': -3}}, 'gb': {'real': '', 'pagado': False, 'fact': 'roto'},
                        'gc': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [hh],
            'meta': {'schemaVersion': 4, 'appVersion': '3.8', 'vistoNovedades': ['3.9'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    st = lambda page, i: get(page, 'current')['gastos'][i]
    cg = lambda page, i: next(x for x in get(page, 'config')['gastos'] if x['id'] == i)
    def abrir(page, i):
        page.click(f'#app .row-main[data-act=edit-gasto][data-id={i}]'); page.wait_for_selector('.sheet #ir-fact'); page.click('.sheet #ir-fact'); page.wait_for_selector('.sheet [name=consumo]')
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'factura {w} {theme}'
        print(f'\n== Datos de la factura (v3.9) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        c = get(page, 'current')['gastos']; a = cg(page, 'ga')
        check('fact' not in c['ga'] and 'fact' not in c['gb'], f'{label}: datos de factura inválidos se limpian {c["ga"]} {c["gb"]}')
        check('unidad' not in a and 'cliente' not in a and a['vence'] == 10, f'{label}: unidad y cliente inválidos se limpian {a}')
        check(get(page, 'meta')['schemaVersion'] == page.evaluate('SCHEMA_VERSION') and get(page, 'current')['gastos']['ga']['real'] == 41000, f'{label}: sin cambio de esquema ni pérdida')
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        page.click('#app .row-main[data-act=edit-gasto][data-id=gc]'); page.wait_for_selector('.sheet [name=nombre]')
        check(page.locator('.sheet #fact-bloque').count() == 0, f'{label}: sin bloque en un gasto que no toca este mes')
        page.keyboard.press('Escape'); page.wait_for_timeout(150)
        page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #fact-bloque')
        check('Período, consumo, número de cliente y vencimientos' in txt(page, '.sheet #fact-bloque') and txt(page, '.sheet #ir-fact') == 'Cargar datos', f'{label}: bloque vacío en la hoja ({txt(page, ".sheet #fact-bloque")!r})')
        page.click('.sheet #ir-fact'); page.wait_for_selector('.sheet [name=consumo]')
        check(txt(page, '#sheet-title') == 'Factura de Luz de prueba', f'{label}: título de la hoja')
        check('Octubre 2026' in txt(page, '.sheet #fact-prev') and '230 kWh' in txt(page, '.sheet #fact-prev') and '1/9 al 30/9' in txt(page, '.sheet #fact-prev'), f'{label}: última factura cargada ({txt(page, ".sheet #fact-prev")!r})')
        check(page.locator('.sheet #fact-dia').is_hidden(), f'{label}: sin casilla de día sin vencimiento')
        page.fill('.sheet [name=desde]', '2026-10-31'); page.fill('.sheet [name=hasta]', '2026-10-01'); page.fill('.sheet [name=consumo]', 'abc')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(150)
        check(page.get_attribute('.sheet [name=hasta]', 'aria-invalid') == 'true' and page.get_attribute('.sheet [name=consumo]', 'aria-invalid') == 'true' and 'fact' not in st(page, 'ga'), f'{label}: fechas al revés y consumo con letras no guardan')
        page.fill('.sheet [name=desde]', '2026-10-01'); page.fill('.sheet [name=hasta]', '2026-10-31'); page.fill('.sheet [name=consumo]', '1.245,5')
        page.select_option('.sheet [name=unidad]', 'kWh'); page.fill('.sheet [name=cliente]', 'CL-0001')
        page.fill('.sheet [name=vence1]', '2026-11-20'); page.fill('.sheet [name=vence2]', '2026-11-12')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(150)
        check(page.get_attribute('.sheet [name=vence2]', 'aria-invalid') == 'true' and 'fact' not in st(page, 'ga'), f'{label}: 2.º vencimiento antes del 1.º no guarda')
        page.fill('.sheet [name=vence1]', '2026-11-12'); page.fill('.sheet [name=vence2]', '2026-11-20'); page.wait_for_timeout(100)
        check(page.locator('.sheet #fact-dia').is_visible() and 'Usar el día 12' in txt(page, '.sheet #fact-dia') and 'día 10' in txt(page, '.sheet #fact-dia') and not page.is_checked('.sheet [name=usarDia]'), f'{label}: casilla del día (sin tildar si ya tenía día)')
        page.wait_for_timeout(250); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja de la factura {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'factura-hoja-{w}-{theme}.png'))
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        s = st(page, 'ga'); a = cg(page, 'ga')
        check(s.get('fact') == {'desde': '2026-10-01', 'hasta': '2026-10-31', 'vence1': '2026-11-12', 'vence2': '2026-11-20', 'consumo': 1245.5}, f'{label}: datos del mes guardados {s.get("fact")}')
        check(a.get('cliente') == 'CL-0001' and a.get('unidad') == 'kWh' and a['vence'] == 10 and s['real'] == 41000, f'{label}: cliente y unidad en el gasto, día sin cambiar {a}')
        check('Datos de la factura guardados' in txt(page, '#toast') and '1.245,5 kWh' in txt(page, '#app [data-key=g-ga]'), f'{label}: toast y consumo en la fila ({txt(page, "#app [data-key=g-ga] .row-meta")!r})')
        page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #fact-bloque')
        bt = txt(page, '.sheet #fact-bloque')
        check('1/10 al 31/10 · 1.245,5 kWh · vence 12/11 y 20/11 · Cliente CL-0001' in bt and txt(page, '.sheet #ir-fact') == 'Ver o editar', f'{label}: el bloque resume ({bt!r})')
        page.fill('.sheet [name=nota]', 'nota de prueba'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check(cg(page, 'ga').get('cliente') == 'CL-0001' and cg(page, 'ga')['nota'] == 'nota de prueba', f'{label}: guardar el gasto no borra el cliente')
        abrir(page, 'ga')
        check(page.input_value('.sheet [name=consumo]') == '1.245,5' and page.input_value('.sheet [name=vence1]') == '2026-11-12' and page.input_value('.sheet [name=cliente]') == 'CL-0001', f'{label}: la hoja trae lo guardado')
        page.check('.sheet [name=usarDia]'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check(cg(page, 'ga')['vence'] == 12 and 'ahora vence el día 12' in txt(page, '#toast'), f'{label}: usar el día de la factura ({txt(page, "#toast")!r})')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check(cg(page, 'ga')['vence'] == 10 and st(page, 'ga').get('fact', {}).get('consumo') == 1245.5, f'{label}: Deshacer vuelve el día y conserva los datos')
        # gasto sin día: la casilla viene tildada; Volver regresa a la hoja del gasto
        abrir(page, 'gb')
        page.fill('.sheet [name=vence1]', '2026-11-18'); page.wait_for_timeout(100)
        check(page.locator('.sheet #fact-dia').is_visible() and page.is_checked('.sheet [name=usarDia]') and 'Todavía no tiene' in txt(page, '.sheet #fact-dia'), f'{label}: sin día: casilla tildada')
        page.fill('.sheet [name=vence1]', '2026-12-18'); page.wait_for_timeout(100)
        check(page.locator('.sheet #fact-dia').is_hidden(), f'{label}: vencimiento de otro mes: sin casilla')
        page.fill('.sheet [name=vence1]', '2026-11-18'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check(cg(page, 'gb')['vence'] == 18 and st(page, 'gb')['fact'] == {'vence1': '2026-11-18'}, f'{label}: gasto sin día toma el de la factura {cg(page, "gb")}')
        abrir(page, 'gb'); page.click('.sheet button:has-text("Volver")'); page.wait_for_timeout(200)
        check(txt(page, '#sheet-title') == 'Editar gasto fijo' and page.input_value('.sheet [name=nombre]') == 'Agua de prueba', f'{label}: Volver regresa a la hoja del gasto')
        page.click('.sheet #ir-fact'); page.wait_for_selector('.sheet [name=vence1]')
        page.fill('.sheet [name=vence1]', ''); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check('fact' not in st(page, 'gb') and cg(page, 'gb')['vence'] == 18 and 'borrados' in txt(page, '#toast'), f'{label}: vaciar todo borra los datos del mes')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Gastos fijos {malos[:3]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'factura-lista-{w}-{theme}.png'), full_page=True)
        page.reload(); page.wait_for_selector('.hero')
        check(st(page, 'ga')['fact']['consumo'] == 1245.5 and cg(page, 'ga')['unidad'] == 'kWh', f'{label}: se recuerda al recargar')
        page.click('[data-act=cerrar-mes] >> visible=true'); page.wait_for_selector('.sheet'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        hs = get(page, 'history'); fx = hs[0]['detalle'].get('facturas', {})
        check(set(fx) == {'ga'} and fx['ga']['consumo'] == 1245.5 and fx['ga']['unidad'] == 'kWh' and fx['ga']['cliente'] == 'CL-0001' and fx['ga']['monto'] == 41000 and fx['ga']['nombre'] == 'Luz de prueba', f'{label}: al cerrar queda en el historial {fx}')
        check(all('fact' not in v for v in get(page, 'current')['gastos'].values()) and cg(page, 'ga').get('cliente') == 'CL-0001', f'{label}: el mes nuevo arranca sin datos de factura y conserva el cliente')
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        abrir(page, 'ga')
        check('Noviembre 2026' in txt(page, '.sheet #fact-prev') and '1.245,5 kWh' in txt(page, '.sheet #fact-prev'), f'{label}: en el mes nuevo recuerda la última factura ({txt(page, ".sheet #fact-prev")!r})')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def paquete_url(d):
    import base64
    raw = json.dumps(d, ensure_ascii=False, separators=(',', ':')).encode()
    return URL + '#paquete=' + base64.urlsafe_b64encode(raw).decode().rstrip('=')

def simple40(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    def g(i, n, m, c='servicios', nota=''): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': c, 'vence': '', 'nota': nota, 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}
    gs = [g('t1', 'Tarjeta de crédito Mastercard Banco Nación', 800000, 'tarjeta'), g('t2', 'Tarjeta de crédito Visa Banco Ciudad', 800000, 'tarjeta'),
          g('c1', 'Colegio (de prueba)', 500000, 'educacion', 'Escuela de prueba'), g('k1', 'Cochera (Auto)', 300000, 'transporte', 'Monto actualizado'),
          g('s1', 'Consultas de prueba', 0, 'salud'), g('l1', 'Luz de prueba', 60000, 'servicios', 'Rango: $50.000 - $100.000')]
    ings = [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 1000000, 'nota': ''}, {'id': 'i2', 'nombre': 'Guardias en Hospital X', 'estimado': 200000, 'nota': ''}]
    seed = {'config': {'ingresos': ings, 'gastos': gs, 'presupuestos': {}, 'ajusteDic26': 'si'},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {x['id']: {'real': '', 'pagado': False} for x in gs}, 'ingresos': {'i1': {'real': '', 'cobrado': False}, 'i2': {'real': '', 'cobrado': False}},
                        'movimientos': [{'id': 'm1', 'desc': 'Súper de prueba', 'monto': 85000, 'categoria': 'comida', 'fecha': '2026-12-01', 'ts': 1}], 'traes': {'monto': 300000, 'de': 'Noviembre 2026'}},
            'history': [], 'meta': {'schemaVersion': 4, 'appVersion': '3.9', 'vistoNovedades': ['4.0'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1796100000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-12-02T10:00:00'
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def doc(clave, concepto, pesos, usd=0, perc=0, mes='2026-12'):
        return {'id': f'{mes}-{clave}', 'mes': mes, 'clave': clave, 'concepto': concepto, 'cuenta': 'Banco de prueba', 'pesos': pesos, 'usd': usd, 'percepcion': perc, 'vence': '2026-12-03', 'fuente': 'Prueba', 'pdf': {'id': 'no-se-usa'}}
    paq = {'v': 1, 'titulo': 'Resúmenes de prueba', 'limpiarNotas': True, 'fechaPago': '2026-12-01',
           'docs': [doc('mc-nacion', 'Mastercard de prueba', 110000, 10, 3000), doc('visa-ciudad', 'Visa de prueba', 220000), doc('expensas', 'Expensas de prueba', 99000)],
           'pagados': ['mc-nacion', 'visa-ciudad'],
           'cambios': [{'t': 'g', 'busca': 'colegio', 'nombre': 'Escuela de prueba', 'nota': ''}, {'t': 'g', 'busca': 'cochera (auto)', 'estimado': 310000},
                       {'t': 'g', 'busca': 'mastercard banco nacion', 'nombre': 'Mastercard Banco Nación', 'estimado': 107000}, {'t': 'i', 'busca': 'hospital x', 'eventual': True}, {'t': 'g', 'busca': 'no existe', 'estimado': 1}]}
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'v4.0 {w} {theme}'
        print(f'\n== Resumen simple, ingresos eventuales, sumar y enlace (v4.0) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        hero = txt(page, '.hero')
        check('Incluye $ 300.000 de noviembre' in hero and hero.index('Incluye') < hero.index('Falta pagar'), f'{label}: «Incluye … de noviembre» arriba de «Falta pagar» ({hero[:160]!r})')
        check('acumulado' in txt(page, '.hero [data-f=movimientos]'), f'{label}: variables acumuladas')
        check(page.locator('#app [data-key=ritmo], #app [data-key=pres], #app [data-key=top5], #app [data-key=comp], #app #traes-card').count() == 0, f'{label}: el Resumen no muestra ritmo, presupuesto, top, comparación ni «lo que te quedó»')
        check('151f3a' in page.evaluate("getComputedStyle(document.querySelector('.logo')).backgroundImage").lower() or '21, 31, 58' in page.evaluate("getComputedStyle(document.querySelector('.logo')).backgroundImage"), f'{label}: logo azul marino')
        check(page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--primary').trim().toLowerCase()") in ('#2b4c8c', '#8db0f2'), f'{label}: color principal azul')
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run=analisis]')
        check(page.locator('.sheet [data-run=traes]').count() == 1 and 'Lo que te quedó de noviembre' in txt(page, '.sheet [data-run=traes]'), f'{label}: menú con Análisis y «Lo que te quedó de noviembre»')
        page.click('.sheet [data-run=traes]'); page.wait_for_selector('.sheet [name=c0]')
        check('Lo que te quedó de noviembre' in txt(page, '#sheet-title'), f'{label}: hoja por cuenta desde el menú'); page.keyboard.press('Escape'); page.wait_for_timeout(200)
        # enlace de actualización
        page.goto(paquete_url(paq)); page.reload(); page.wait_for_selector('.sheet .paq-l')
        check('#paquete' not in page.url, f'{label}: el enlace se borra de la dirección')
        lis = page.evaluate("[...document.querySelectorAll('.sheet .paq-l li')].map(l=>l.innerText.replace(/\\u00a0/g,' '))")
        check(any('Mastercard' in l and '$ 107.000,00 + U$S 10,00 · pagado' in l and 'Mastercard Banco Nación' in l for l in lis) and not any('no existe' in l for l in lis), f'{label}: la hoja muestra los cambios en una línea por ítem {lis}')
        check(any('Notas' in l and '2 notas' in l for l in lis) and any('Cochera' in l and '$ 310.000' in l for l in lis) and any('eventual' in l for l in lis), f'{label}: notas, cochera e ingreso eventual')
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja del enlace {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v40-enlace-{w}-{theme}.png'))
        page.click('.sheet button:has-text("Ahora no")'); page.wait_for_timeout(300)
        check(get(page, 'current')['gastos']['t1']['real'] == '' and get(page, 'docs') is None, f'{label}: «Ahora no» no cambia nada')
        page.goto(paquete_url(paq)); page.reload(); page.wait_for_selector('.sheet .paq-l')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
        c = get(page, 'current')['gastos']; cf = {x['id']: x for x in get(page, 'config')['gastos']}
        check(c['t1']['real'] == 107000 and c['t1']['usd'] == 10 and c['t1']['pagado'] and c['t1']['fechaPago'] == '2026-12-01', f'{label}: Mastercard con el monto, dólares y pagada {c["t1"]}')
        check(c['t2']['real'] == 220000 and c['t2']['pagado'] and c['k1']['real'] == '' and cf['k1']['estimado'] == 310000, f'{label}: Visa pagada y cochera 310.000')
        check(cf['t1']['nombre'] == 'Mastercard Banco Nación' and cf['t1']['estimado'] == 107000 and cf['c1']['nombre'] == 'Escuela de prueba' and cf['c1']['nota'] == '' and cf['l1']['nota'] == '' and cf['k1']['nota'] == '', f'{label}: nombres, estimados y notas')
        check(get(page, 'config')['ingresos'][1].get('eventual') is True and get(page, 'antes-de-paquete') is not None, f'{label}: ingreso eventual y copia previa')
        check('2 montos' in txt(page, '#toast'), f'{label}: aviso (las expensas no tienen gasto en estos datos) ({txt(page, "#toast")!r})')
        dc = txt(page, '#docs-card')
        check('Expensas de prueba' in dc and 'Mastercard de prueba' not in dc, f'{label}: «Lo que vino» solo con lo que falta pagar')
        page.click('#toast-undo'); page.wait_for_timeout(400)
        check(get(page, 'current')['gastos']['t1']['real'] == '' and get(page, 'config')['gastos'][0]['nombre'].startswith('Tarjeta') and get(page, 'docs') == [], f'{label}: Deshacer deja todo como antes')
        page.goto(paquete_url(paq)); page.reload(); page.wait_for_selector('.sheet .paq-l'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
        page.reload(); page.wait_for_selector('.hero')
        check(len(get(page, 'docs')) == 3 and 'Expensas de prueba' in txt(page, '#docs-card') and get(page, 'current')['gastos']['t1']['pagado'], f'{label}: los resúmenes quedan en el dispositivo al recargar')
        page.goto(URL + '#paquete=xx!'); page.reload(); page.wait_for_selector('.hero'); page.wait_for_timeout(200)
        check(page.locator('.sheet').count() == 0, f'{label}: enlace roto: no abre nada')
        # ingreso eventual: mes nuevo → posibles
        check('Eventual' in txt(page, '#app [data-key=i-i2]'), f'{label}: etiqueta «Eventual»')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en el Resumen {malos[:3]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'v40-resumen-{w}-{theme}.png'), full_page=True)
        page.click('[data-act=cerrar-mes] >> visible=true'); page.wait_for_selector('.sheet'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
        check(get(page, 'current')['ingresos']['i2'].get('fuera') is True and page.locator('#app [data-key=ip-i2]').count() == 1 and page.locator('#app [data-key=i-i2]').count() == 0, f'{label}: el mes nuevo lo deja en «Posibles este mes»')
        t0 = page.evaluate('totals().ingresos')
        check(t0 == 1000000, f'{label}: el eventual no suma ({t0})')
        page.click('#app [data-act=ing-sumar][data-id=i2]'); page.wait_for_timeout(300)
        check(page.evaluate('totals().ingresos') == 1200000 and 'fuera' not in get(page, 'current')['ingresos']['i2'], f'{label}: «Sumar» lo suma este mes')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check(page.evaluate('totals().ingresos') == 1000000, f'{label}: Deshacer lo saca')
        page.click('#app [data-act=ing-sumar][data-id=i2]'); page.wait_for_timeout(300)
        page.click('#app .row-main[data-act=edit-ingreso][data-id=i2]'); page.wait_for_selector('.sheet [name=tipo]')
        check(page.is_checked('.sheet [name=tipo][value=eventual]') and txt(page, '.sheet #lbl-ing-est') == 'Monto habitual', f'{label}: hoja del ingreso eventual')
        page.click('.sheet button:has-text("Este mes no")'); page.wait_for_timeout(300)
        check(get(page, 'current')['ingresos']['i2'].get('fuera') is True, f'{label}: «Este mes no» lo vuelve a posibles')
        page.click('#app .row-main[data-act=edit-ingreso][data-id=i1]'); page.wait_for_selector('.sheet [name=tipo]')
        page.check('.sheet [name=tipo][value=eventual]'); page.wait_for_timeout(100)
        check('Posibles este mes' in txt(page, '.sheet #tipo-hint'), f'{label}: explica qué pasa con un eventual')
        page.keyboard.press('Escape'); page.wait_for_timeout(200)
        # nuevo ingreso eventual: este mes suma
        page.click('#app [data-act=add-ingreso]'); page.wait_for_selector('.sheet [name=nombre]')
        page.fill('.sheet [name=nombre]', 'Guardia suelta de prueba'); page.fill('.sheet [name=estimado]', '50000'); page.check('.sheet [name=tipo][value=eventual]')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        ni = get(page, 'config')['ingresos'][-1]
        check(ni['eventual'] is True and page.evaluate('totals().ingresos') == 1050000, f'{label}: un eventual nuevo suma este mes')
        # hoja del gasto: más corta y «Sumar a este mes»
        page.evaluate('window.CM_MAS_ABIERTO = false; ui.gastoMas = undefined')
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        page.click('#app .row-main[data-act=edit-gasto][data-id=s1]'); page.wait_for_selector('.sheet [name=sumar]')
        check(not page.is_visible('.sheet [name=categoria]') and page.is_visible('.sheet [name=real]') and page.is_visible('.sheet #g-mas summary'), f'{label}: «Más opciones» cerrado por defecto')
        page.fill('.sheet [name=sumar]', '20.000'); page.wait_for_timeout(100)
        check('$ 20.000' in txt(page, '.sheet #sumar-hint'), f'{label}: dice cómo va a quedar')
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja del gasto {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v40-gasto-{w}-{theme}.png'))
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check(get(page, 'current')['gastos']['s1']['real'] == 20000 and 'Sumado $ 20.000' in txt(page, '#toast'), f'{label}: suma al mes')
        check('vs est' not in txt(page, '#app [data-key=g-s1]'), f'{label}: sin estimado no compara')
        page.click('#app .row-main[data-act=edit-gasto][data-id=s1]'); page.wait_for_selector('.sheet [name=sumar]')
        page.fill('.sheet [name=sumar]', '5000'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check(get(page, 'current')['gastos']['s1']['real'] == 25000, f'{label}: se acumula')
        page.click('#app .row-main[data-act=edit-gasto][data-id=s1]'); page.wait_for_selector('.sheet [name=sumar]')
        page.click('.sheet #g-mas summary'); page.fill('.sheet [name=vence]', '45'); page.click('.sheet #g-mas summary'); page.wait_for_timeout(100)
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
        check(page.evaluate("document.querySelector('.sheet #g-mas').open") and page.get_attribute('.sheet [name=vence]', 'aria-invalid') == 'true', f'{label}: un error dentro de «Más opciones» lo abre')
        page.keyboard.press('Escape'); page.wait_for_timeout(200)
        page.click('#app .row-main[data-act=edit-gasto][data-id=s1]'); page.wait_for_selector('.sheet #g-mas')
        check(page.evaluate("document.querySelector('.sheet #g-mas').open"), f'{label}: recuerda «Más opciones» abierto')
        page.keyboard.press('Escape')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    m = json.loads(pathlib.Path(HTML).with_name('manifest.json').read_text())
    check(m['theme_color'].lower() == '#151f3a', 'manifest azul marino')

def recibos(b):
    """(v4.1, ítem 37) Recibos de sueldo: esquema 5 con migración, hoja por empleador y mes, archivo, meses que faltan, aviso de repetido, visor, descarga, Deshacer."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo de prueba', 'estimado': 500000, 'nota': ''}],
                       'gastos': [{'id': 'ga', 'nombre': 'Luz de prueba', 'estimado': 30000, 'categoria': 'servicios', 'vence': 20, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}], 'presupuestos': {}},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {'ga': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [],
            'meta': {'schemaVersion': 4, 'appVersion': '4.0.2', 'vistoNovedades': ['4.0.2'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1796000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-12-03T10:00:00'
    PDF = {'name': 'recibo-inventado.pdf', 'mimeType': 'application/pdf', 'buffer': b'%PDF-1.4\n% recibo inventado para pruebas\n' * 40}
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'recibos {w} {theme}'
        print(f'\n== Recibos de sueldo (v4.1) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        cfg = get(page, 'config')
        check(get(page, 'meta')['schemaVersion'] == 5 and cfg.get('recibos') == [] and get(page, 'pre-migracion-esquema-4') is not None, f'{label}: esquema 5, recibos vacíos y copia pre-migración')
        check(cfg['gastos'][0]['nombre'] == 'Luz de prueba' and cfg['ingresos'][0]['estimado'] == 500000, f'{label}: no se pierde nada al migrar')
        check(page.locator('#ingresos-card [data-act=recibos]').count() == 1, f'{label}: enlace abajo de Ingresos')
        page.click('#ingresos-card [data-act=recibos]'); page.wait_for_selector('.sheet .arch-vacio')
        check('Todavía no cargaste recibos' in txt(page, '.sheet'), f'{label}: estado vacío con indicación')
        page.click('.sheet .actions button:has-text("Agregar recibo")'); page.wait_for_selector('.sheet input[name=emp]')
        check(txt(page, '#sheet-title') == 'Nuevo recibo de sueldo' and page.input_value('.sheet input[name=mes]') == '2026-11', f'{label}: recibo nuevo con el mes pasado')
        page.fill('.sheet input[name=mes]', '')
        page.click('.sheet .actions button:has-text("Agregar")'); page.wait_for_timeout(150)
        check(page.locator('.sheet .f-msg:not(.warn)').count() == 2 and get(page, 'config')['recibos'] == [], f'{label}: empleador y mes obligatorios, sin guardar')
        page.fill('.sheet input[name=emp]', 'Empleo de prueba'); page.fill('.sheet input[name=mes]', '2026-08'); page.fill('.sheet input[name=neto]', '850.000')
        page.set_input_files('.sheet #rec-file', PDF); page.wait_for_selector('.sheet [data-rq]')
        check('se guarda con el recibo' in txt(page, '.sheet #adj-msg') and page.evaluate("archivoAdj().length") == 0, f'{label}: archivo pendiente hasta «Agregar»')
        page.click('.sheet .actions button:has-text("Agregar")'); page.wait_for_selector('.sheet .rec-f')
        rs = get(page, 'config')['recibos']
        check(len(rs) == 1 and rs[0]['emp'] == 'Empleo de prueba' and rs[0]['mes'] == '2026-08' and rs[0]['neto'] == 850000 and len(rs[0].get('adj', [])) == 1, f'{label}: recibo guardado {rs}')
        aid = rs[0]['adj'][0]['id']
        check(page.evaluate(f"adjGet('{aid}').then(r => !!r && r.recibo === '{rs[0]['id']}')"), f'{label}: el PDF queda en IndexedDB')
        chips = page.locator('.sheet .rec-chip').all_inner_texts()
        check(chips == ['Nov 2026', 'Oct 2026', 'Sept 2026'] or chips == ['Nov 2026', 'Oct 2026', 'Sep 2026'], f'{label}: meses que faltan {chips}')
        check('Agosto 2026' in txt(page, '.sheet .rec-f') and '$ 850.000' in txt(page, '.sheet .rec-f'), f'{label}: fila con mes y neto')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'recibos-lista-{w}-{theme}.png'))
        # un mes que falta: se abre con todo completo
        page.click('.sheet .rec-chip >> nth=0'); page.wait_for_selector('.sheet input[name=emp]')
        check(page.input_value('.sheet input[name=emp]') == 'Empleo de prueba' and page.input_value('.sheet input[name=mes]') == '2026-11', f'{label}: el mes que falta viene completo')
        page.click('.sheet .actions button:has-text("Agregar")'); page.wait_for_selector('.sheet .rec-f >> nth=1')
        check(page.locator('.sheet .rec-chip').count() == 2 and len(get(page, 'config')['recibos']) == 2, f'{label}: quedan 2 meses por cargar')
        # repetido: aviso con «Agregar igual»; «Volver» no guarda
        page.click('.sheet .actions button:has-text("Agregar recibo")'); page.wait_for_selector('.sheet input[name=emp]')
        page.fill('.sheet input[name=emp]', 'empleo de prueba'); page.fill('.sheet input[name=mes]', '2026-08')
        page.click('.sheet .actions button:has-text("Agregar")'); page.wait_for_timeout(150)
        check('Ya hay un recibo' in txt(page, '.sheet .f-msg.warn') and 'igual' in txt(page, '.sheet .actions button[type=submit]'), f'{label}: avisa recibo repetido')
        page.click('.sheet .actions button:has-text("Volver")'); page.wait_for_selector('.sheet .rec-f')
        check(len(get(page, 'config')['recibos']) == 2, f'{label}: «Volver» no guarda')
        # abrir, ver y descargar
        page.click(f'.sheet [data-rec-abrir="{rs[0]["id"]}"]'); page.wait_for_selector('.sheet [data-rv]')
        page.screenshot(path=str(SHOTS / f'recibos-hoja-{w}-{theme}.png'))
        page.click('.sheet [data-rv]'); page.wait_for_selector('.sheet .vis-pdf')
        check(txt(page, '#sheet-title') == 'Comprobante de Recibo Empleo de prueba' and 'Agosto 2026' in txt(page, '.sheet .vis-meta'), f'{label}: visor del recibo')
        with page.expect_download() as dl:
            page.click('.sheet .actions button:has-text("Descargar")')
        check(dl.value.suggested_filename == '2026-08 Recibo Empleo de prueba.pdf', f'{label}: descarga ordenada ({dl.value.suggested_filename})')
        page.click('.sheet .actions button:has-text("Volver")'); page.wait_for_selector('.sheet [data-rv]')
        # editar el neto
        page.fill('.sheet input[name=neto]', '900000'); page.click('.sheet .actions button:has-text("Guardar")'); page.wait_for_selector('.sheet .rec-f')
        check(get(page, 'config')['recibos'][0]['neto'] == 900000, f'{label}: se edita el neto')
        # eliminar y deshacer
        page.click(f'.sheet [data-rec-abrir="{rs[0]["id"]}"]'); page.wait_for_selector('.sheet [data-rv]')
        page.click('.sheet .actions button:has-text("Eliminar")'); page.wait_for_selector('#toast-undo')
        check(len(get(page, 'config')['recibos']) == 1, f'{label}: recibo eliminado')
        page.click('#toast-undo'); page.wait_for_timeout(250)
        rs2 = get(page, 'config')['recibos']
        check(len(rs2) == 2 and rs2[0]['id'] == rs[0]['id'] and rs2[0]['adj'][0]['id'] == aid, f'{label}: Deshacer lo devuelve en su lugar con su archivo')
        page.keyboard.press('Escape'); page.wait_for_timeout(100)
        check('2' in txt(page, '#ingresos-card [data-act=recibos]'), f'{label}: el enlace muestra la cantidad')
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run=recibos]')
        check('2 cargados' in txt(page, '.sheet [data-run=recibos]'), f'{label}: opción en el menú')
        page.keyboard.press('Escape')
        page.reload(); page.wait_for_selector('.hero')
        check(len(get(page, 'config')['recibos']) == 2 and page.evaluate(f"adjGet('{aid}').then(r => !!r)"), f'{label}: todo sigue después de recargar (el archivo no se purgó)')
        no_hscroll(page, w, label + ' resumen')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    # respaldo del esquema 4 restaurado migra con recibos vacíos; recibos inválidos se limpian
    print('\n== Recibos de sueldo (v4.1): limpieza y respaldo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    r = page.evaluate("limpiarRecibos([{emp:'A', mes:'2026-13'}, {emp:'', mes:'2026-01'}, {emp:' B ', mes:'2026-02', neto:'x', adj:[{nombre:'sin id'}]}, null])")
    check(len(r) == 1 and r[0]['emp'] == 'B' and r[0]['neto'] == '' and 'adj' not in r[0], f'limpia recibos inválidos {r}')
    d = page.evaluate("migrateData({config:{ingresos:[],gastos:[]}, current:{}, history:[]}, 4)")
    check(d['config']['recibos'] == [], 'migración 4 → 5 agrega la lista vacía')
    check(not errs, f'sin errores {errs}'); ctx.close()

def recibo_detalle(b):
    """(v4.3, ítem 38) Detalle del recibo: bruto, descuentos y adicionales opcionales, cuenta en vivo, «Usar como neto», avisos, limpieza, sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo de prueba', 'estimado': 500000, 'nota': ''}], 'gastos': [], 'presupuestos': {},
                       'recibos': [{'id': 'r0', 'emp': 'Hospital Prueba', 'mes': '2026-10', 'neto': 700000, 'nota': 'viejo, sin detalle'}]},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [],
            'meta': {'schemaVersion': 5, 'appVersion': '4.2', 'vistoNovedades': ['4.2'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1796000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-12-06T10:00:00'
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'detalle {w} {theme}'
        print(f'\n== Detalle del recibo (v4.3) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        check(get(page, 'meta')['schemaVersion'] == 5 and get(page, 'config')['recibos'][0]['neto'] == 700000 and 'det' not in get(page, 'config')['recibos'][0], f'{label}: recibo viejo intacto, sin cambio de esquema')
        page.click('#ingresos-card [data-act=recibos]'); page.wait_for_selector('.sheet .rec-f')
        page.click('.sheet [data-rec-abrir=r0]'); page.wait_for_selector('.sheet #rec-det')
        check(not page.evaluate("document.querySelector('#rec-det').open") and 'opcional' in txt(page, '#rec-det summary'), f'{label}: «Detalle del recibo» cerrado si no tiene datos')
        page.click('#rec-det summary'); page.wait_for_selector('.sheet input[name=d_bruto]')
        check(page.locator('.sheet input[name^=d_]').count() == 10, f'{label}: bruto, 6 descuentos y 3 adicionales')
        page.fill('.sheet input[name=neto]', '')
        page.fill('.sheet input[name=d_bruto]', '1.000.000'); page.fill('.sheet input[name=d_jub]', '110.000'); page.fill('.sheet input[name=d_pami]', '30000')
        page.fill('.sheet input[name=d_os]', '30.000'); page.fill('.sheet input[name=d_gan]', '80.000,50'); page.fill('.sheet input[name=d_guard]', '200.000')
        c = txt(page, '#rec-cuenta')
        check('$ 1.000.000' in c and '$ 250.000,50' in c and '= $ 749.999,50' in c and '25 %' in c and 'Usar como neto' in c and '$ 200.000' in c, f'{label}: cuenta en vivo «{c}»')
        page.click('#rec-usar-neto'); page.wait_for_timeout(80)
        check(page.input_value('.sheet input[name=neto]') == '749.999,5' and 'Coincide con el neto' in txt(page, '#rec-cuenta'), f'{label}: «Usar como neto» completa el neto')
        page.screenshot(path=str(SHOTS / f'detalle-hoja-{w}-{theme}.png'))
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en el detalle {malos[:3]}')
        no_hscroll(page, w, label)
        # error en un campo del detalle: no guarda
        page.fill('.sheet input[name=d_sind]', 'abc')
        page.click('.sheet .actions button:has-text("Guardar")'); page.wait_for_timeout(150)
        check(page.locator('.sheet .f-msg:not(.warn)').count() == 1 and 'det' not in get(page, 'config')['recibos'][0], f'{label}: monto inválido en el detalle no guarda')
        page.fill('.sheet input[name=d_sind]', '')
        # neto que no coincide: aviso con «Guardar igual»
        page.fill('.sheet input[name=neto]', '700.000')
        check('(−$ 49.999,50)' in txt(page, '#rec-cuenta'), f'{label}: muestra la diferencia con el neto')
        page.click('.sheet .actions button:has-text("Guardar")'); page.wait_for_timeout(150)
        check('Bruto − descuentos da $ 749.999,50' in txt(page, '.sheet .f-msg.warn') and 'igual' in txt(page, '.sheet .actions button[type=submit]') and 'det' not in get(page, 'config')['recibos'][0], f'{label}: avisa si el neto no coincide')
        page.click('.sheet .actions button:has-text("Guardar igual")'); page.wait_for_selector('.sheet .rec-f')
        r = get(page, 'config')['recibos'][0]
        check(r['neto'] == 700000 and r.get('det') == {'bruto': 1000000, 'jub': 110000, 'pami': 30000, 'os': 30000, 'gan': 80000.5, 'guard': 200000}, f'{label}: se guarda solo lo cargado {r.get("det")}')
        f = txt(page, '.sheet .rec-f')
        check('Bruto $ 1.000.000' in f and 'Desc. $ 250.000,50' in f, f'{label}: la fila muestra bruto y descuentos «{f}»')
        # se reabre abierto con los valores; vaciar todo borra el detalle
        page.click('.sheet [data-rec-abrir=r0]'); page.wait_for_selector('.sheet #rec-det[open]')
        check(page.input_value('.sheet input[name=d_gan]') == '80.000,5' and 'descuentos $ 250.000,50' in txt(page, '#rec-det summary'), f'{label}: reabre con el detalle')
        # descuentos mayores que el bruto: aviso
        page.fill('.sheet input[name=d_odesc]', '900.000')
        page.click('.sheet .actions button:has-text("Guardar")'); page.wait_for_timeout(150)
        check('suman más que el bruto' in ' '.join(page.locator('.sheet .f-msg.warn').all_inner_texts()), f'{label}: avisa descuentos mayores que el bruto')
        for k in ['bruto', 'jub', 'pami', 'os', 'gan', 'guard', 'odesc']: page.fill(f'.sheet input[name=d_{k}]', '')
        page.click('.sheet .actions button:has-text("Guardar")'); page.wait_for_selector('.sheet .rec-f')
        check('det' not in get(page, 'config')['recibos'][0] and get(page, 'config')['recibos'][0]['neto'] == 700000, f'{label}: vaciar el detalle lo borra y deja el neto')
        # recibo nuevo con detalle
        page.click('.sheet .actions button:has-text("Agregar recibo")'); page.wait_for_selector('.sheet input[name=emp]')
        page.fill('.sheet input[name=emp]', 'Empleo de prueba'); page.fill('.sheet input[name=mes]', '2026-11')
        if not page.evaluate("document.querySelector('#rec-det').open"): page.click('#rec-det summary')
        page.fill('.sheet input[name=d_bruto]', '500000'); page.fill('.sheet input[name=d_hext]', '50000')
        check('Cargá los descuentos' in txt(page, '#rec-cuenta') and '$ 50.000' in txt(page, '#rec-cuenta'), f'{label}: sin descuentos no calcula y muestra adicionales')
        page.click('.sheet .actions button:has-text("Agregar")'); page.wait_for_selector('.sheet .rec-f >> nth=1')
        rn = [x for x in get(page, 'config')['recibos'] if x['mes'] == '2026-11'][0]
        check(rn.get('det') == {'bruto': 500000, 'hext': 50000} and rn['neto'] == '', f'{label}: recibo nuevo con detalle {rn}')
        page.keyboard.press('Escape')
        page.reload(); page.wait_for_selector('.hero')
        check([x for x in get(page, 'config')['recibos'] if x['mes'] == '2026-11'][0].get('det') == {'bruto': 500000, 'hext': 50000}, f'{label}: sigue después de recargar')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    print('\n== Detalle del recibo (v4.3): limpieza')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    r = page.evaluate("limpiarRecibos([{emp:'A', mes:'2026-01', det:{bruto:'1000', jub:-5, os:'x', gan:0, raro:9, hext:1e12}}, {emp:'B', mes:'2026-02', det:[1]}, {emp:'C', mes:'2026-03', det:{jub:''}}])")
    check(r[0].get('det') == {'bruto': 1000, 'gan': 0} and 'det' not in r[1] and 'det' not in r[2], f'limpia el detalle inválido {r}')
    check(not errs, f'sin errores {errs}'); ctx.close()

def recibo_evo(b):
    """(v4.4, ítem 39) Gráfico de evolución del neto por empleador: solo lee config.recibos, sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    recs = [{'id': 'a1', 'emp': 'Hospital Prueba', 'mes': '2026-06', 'neto': 800000, 'nota': '', 'det': {'bruto': 1000000}},
            {'id': 'a2', 'emp': 'Hospital Prueba', 'mes': '2026-07', 'neto': 820000, 'nota': '', 'det': {'bruto': 1020000}},
            {'id': 'a3', 'emp': 'Hospital Prueba', 'mes': '2026-09', 'neto': 900000, 'nota': ''},
            {'id': 'a4', 'emp': 'Hospital Prueba', 'mes': '2026-10', 'neto': 860000, 'nota': '', 'det': {'bruto': 1100000}},
            {'id': 'a5', 'emp': 'Hospital Prueba', 'mes': '2026-10', 'neto': 40000, 'nota': 'complemento'},
            {'id': 'a6', 'emp': 'Hospital Prueba', 'mes': '2026-08', 'neto': '', 'nota': 'sin neto'},
            {'id': 'b1', 'emp': 'Clínica Ejemplo', 'mes': '2026-10', 'neto': 300000, 'nota': ''},
            {'id': 'b2', 'emp': 'Clínica Ejemplo', 'mes': '2026-11', 'neto': '', 'nota': ''},
            {'id': 'c1', 'emp': 'Solo Uno', 'mes': '2026-11', 'neto': 100000, 'nota': ''}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo de prueba', 'estimado': 500000, 'nota': ''}], 'gastos': [], 'presupuestos': {}, 'recibos': recs},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [],
            'meta': {'schemaVersion': 5, 'appVersion': '4.3', 'vistoNovedades': ['4.3'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1796000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-12-07T10:00:00'
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'evolución {w} {theme}'
        print(f'\n== Evolución del neto (v4.4) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        antes = get(page, 'config')['recibos']
        s_ = page.evaluate("recSerie(config.recibos.filter(r=>r.emp==='Hospital Prueba'))")
        check([m['mes'] for m in s_['meses']] == ['2026-06', '2026-07', '2026-08', '2026-09', '2026-10'] and [m['neto'] for m in s_['meses']] == [800000, 820000, None, 900000, 900000], f'{label}: serie por mes con corte y suma del mismo mes {[m["neto"] for m in s_["meses"]]}')
        check([m['bruto'] for m in s_['meses']] == [1000000, 1020000, None, None, 1100000], f'{label}: bruto del detalle')
        page.click('#ingresos-card [data-act=recibos]'); page.wait_for_selector('.sheet .rec-f')
        check(page.locator('.sheet .rec-evo').count() == 1 and page.locator('.sheet .rec-evo[data-rec-evo-emp="Hospital Prueba"]').count() == 1, f'{label}: gráfico solo para el empleador con 2+ meses con neto')
        check('Anotá el neto de otro mes' in txt(page, '.sheet'), f'{label}: pista para el empleador con un solo neto y más recibos')
        d = page.get_attribute('.rec-evo svg path[stroke="var(--primary)"]', 'd')
        check(d.count('M') == 2 and d.count('L') == 2, f'{label}: la línea del neto se corta en el mes sin neto «{d}»')
        check(page.locator('.rec-evo svg path[stroke-dasharray]').count() == 1 and 'Bruto' in txt(page, '.rec-evo-ley'), f'{label}: bruto punteado con leyenda')
        r = txt(page, '.rec-evo-res')
        check('Último neto: $ 900.000 (Oct 2026)' in r and 'igual que Sep 2026' in r and 'Promedio $ 855.000 en 4 meses' in r and 'más alto $ 900.000 (Sep 2026)' in r, f'{label}: resumen «{r}»')
        aria = page.get_attribute('.rec-evo svg', 'aria-label').replace('\xa0', ' ')
        check('de Junio 2026 a Octubre 2026' in aria and 'mínimo $ 800.000 en Junio 2026' in aria, f'{label}: descripción accesible «{aria}»')
        check(page.locator('.rec-evo svg circle.hit').count() == 4, f'{label}: un punto tocable por mes con datos')
        page.wait_for_timeout(400)  # que termine la animación de la hoja antes de medir contraste
        page.screenshot(path=str(SHOTS / f'evo-{w}-{theme}.png'))
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA {malos[:3]}')
        no_hscroll(page, w, label)
        page.locator('.rec-evo svg circle.hit').nth(1).dispatch_event('click'); page.wait_for_selector('.sheet input[name=emp]')
        check(page.input_value('.sheet input[name=mes]') == '2026-07' and page.input_value('.sheet input[name=emp]') == 'Hospital Prueba', f'{label}: tocar un punto abre ese recibo')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        check(get(page, 'config')['recibos'] == antes and get(page, 'meta')['schemaVersion'] == 5, f'{label}: no cambia los datos ni el esquema')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    print('\n== Evolución del neto (v4.4): casos')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    r = page.evaluate("""(()=>{ const l=[]; for(let i=0;i<30;i++){ const y=2024+Math.floor(i/12), m=i%12+1; l.push({id:'z'+i, emp:'X', mes:`${y}-${String(m).padStart(2,'0')}`, neto:1000+i}); }
        const s=recSerie(l); return {n:s.meses.length, prim:s.meses[0].mes, ult:s.meses.at(-1).mes, vacio:recSerie([{id:'q',emp:'X',mes:'2026-01',neto:''}]).meses.length,
          sube:recEvoBloque([{id:'u1',emp:'X',mes:'2026-01',neto:100},{id:'u2',emp:'X',mes:'2026-02',neto:110}]), uno:recEvoBloque([{id:'v',emp:'X',mes:'2026-01',neto:100}])}; })()""")
    check(r['n'] == 24 and r['prim'] == '2024-07' and r['ult'] == '2026-06' and r['vacio'] == 0, f'hasta 24 meses, sin neto no hay serie {r["n"]} {r["prim"]} {r["ult"]}')
    check('▲ 10 %' in r['sube'] and 'class="up"' in r['sube'] and r['uno'] == '', 'variación en % y nada con un solo recibo')
    page.evaluate("PRIV.on=true")
    check('$ •••' in page.evaluate("recEvoBloque(config.recibos.filter(r=>r.emp==='Hospital Prueba'))").replace('\xa0', ' '), 'con «Ocultar montos» no muestra cifras')
    check(not errs, f'sin errores {errs}'); ctx.close()

def recibo_baja(b):
    """(v4.5, ítem 40) Aviso de neto más bajo que el recibo anterior o que lo esperado (Ingresos). Sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    recs = [{'id': 'a1', 'emp': 'Garrahan', 'mes': '2026-10', 'neto': 1000000, 'nota': ''},
            {'id': 'a2', 'emp': 'Garrahan', 'mes': '2026-11', 'neto': 880000, 'nota': '', 'det': {'bruto': 1200000}},
            {'id': 'b1', 'emp': 'Clínica Ejemplo', 'mes': '2026-10', 'neto': 500000, 'nota': ''},
            {'id': 'b2', 'emp': 'Clínica Ejemplo', 'mes': '2026-11', 'neto': 490000, 'nota': ''},
            {'id': 'c1', 'emp': 'Viejo SA', 'mes': '2026-01', 'neto': 500000, 'nota': ''},
            {'id': 'c2', 'emp': 'Viejo SA', 'mes': '2026-02', 'neto': 100000, 'nota': ''}]
    ings = [{'id': 'i1', 'nombre': 'Hospital Garrahan', 'estimado': 950000, 'nota': ''},
            {'id': 'i2', 'nombre': 'Medio aguinaldo', 'estimado': 9000000, 'nota': '', 'sacItem': True},
            {'id': 'i3', 'nombre': 'Clínica Ejemplo', 'estimado': 495000, 'nota': ''}]
    seed = {'config': {'ingresos': ings, 'gastos': [], 'presupuestos': {}, 'recibos': recs},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {}, 'ingresos': {i['id']: {'real': '', 'cobrado': False} for i in ings}, 'movimientos': []},
            'history': [],
            'meta': {'schemaVersion': 5, 'appVersion': '4.4', 'vistoNovedades': ['4.4'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1796000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-12-08T10:00:00'
    print('\n== Neto más bajo (v4.5): cálculo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    r = page.evaluate("""(()=>{ const G=e=>config.recibos.filter(r=>r.emp===e);
        return {g:recBaja(G('Garrahan')), c:recBaja(G('Clínica Ejemplo')), v:recBaja(G('Viejo SA')), esp:recEsperado('Garrahan'), sac:recEsperado('Medio'),
          corto:recEsperado('Ho'), lista:recBajasAviso().map(x=>x.emp),
          uno:recBaja([{id:'u',emp:'Garrahan',mes:'2026-11',neto:900000}]), igual:recBaja([{id:'p',emp:'Z',mes:'2026-10',neto:100},{id:'q',emp:'Z',mes:'2026-11',neto:96}]),
          justo:recBaja([{id:'p',emp:'Z',mes:'2026-10',neto:100},{id:'q',emp:'Z',mes:'2026-11',neto:95}]), sinNeto:recBaja([{id:'p',emp:'Z',mes:'2026-10',neto:''}]),
          suma:recBaja([{id:'p',emp:'Z',mes:'2026-10',neto:100},{id:'q',emp:'Z',mes:'2026-11',neto:50},{id:'s',emp:'Z',mes:'2026-11',neto:40}])}; })()""")
    g = r['g']
    check(g and g['ant']['pct'] == 12 and g['ant']['mes'] == '2026-10' and g['esp']['monto'] == 950000 and g['esp']['dif'] == 70000 and g['id'] == 'a2', f'Garrahan: −12 % contra octubre y $70.000 menos que «Hospital Garrahan» {g}')
    check(r['c'] is None, f'Clínica: −2 % y −1 % no avisa {r["c"]}')
    check(r['v'] and r['v']['ant']['pct'] == 80, 'un recibo viejo también se calcula')
    check(r['esp']['nombre'] == 'Hospital Garrahan' and r['sac'] is None and r['corto'] is None, 'esperado: busca por nombre, sin aguinaldo ni nombres muy cortos')
    check(r['lista'] == ['Garrahan'], f'el Resumen solo avisa lo reciente {r["lista"]}')
    check(r['uno'] and r['uno']['ant'] is None and r['uno']['esp']['dif'] == 50000, 'con un solo recibo compara con lo esperado')
    check(r['igual'] is None and r['justo'] and r['justo']['ant']['pct'] == 5 and r['sinNeto'] is None and r['suma'] is not None and r['suma']['ant']['pct'] == 10, 'umbral del 5 % y recibos del mismo mes sumados')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'neto bajo {w} {theme}'
        print(f'\n== Neto más bajo (v4.5) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        antes = get(page, 'config')
        check(page.locator('#aviso-recibo').count() == 1, f'{label}: aviso en el Resumen')
        a = txt(page, '#aviso-recibo')
        check('Bajó el neto de Garrahan' in a and 'cobraste $ 880.000' in a and '12 % menos que en octubre 2026 ($ 1.000.000)' in a and '$ 70.000 menos que lo esperado ($ 950.000' in a, f'{label}: texto «{a}»')
        page.screenshot(path=str(SHOTS / f'baja-res-{w}-{theme}.png'))
        malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en el Resumen {malos[:3]}')
        no_hscroll(page, w, label)
        page.click('#aviso-recibo [data-act=recibos]'); page.wait_for_selector('.sheet .rec-f')
        check(page.locator('.sheet .rec-baja').count() == 2, f'{label}: aviso en Garrahan y en Viejo SA, no en Clínica')
        rb = txt(page, '.sheet .rec-baja[data-rec-baja="Garrahan"]')
        check('Neto más bajo' in rb and 'Abrir el recibo' in rb, f'{label}: bloque en la hoja «{rb}»')
        page.wait_for_timeout(400)
        page.screenshot(path=str(SHOTS / f'baja-hoja-{w}-{theme}.png'))
        malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en la hoja {malos[:3]}')
        page.click('.sheet .rec-baja[data-rec-baja="Garrahan"] [data-rec-abrir]'); page.wait_for_selector('.sheet input[name=emp]')
        check(page.input_value('.sheet input[name=mes]') == '2026-11', f'{label}: «Abrir el recibo» abre el de noviembre')
        page.fill('.sheet input[name=neto]', '990000'); page.click('.sheet .actions .btn:has-text("Guardar")'); page.wait_for_selector('.sheet .rec-f')
        check(page.locator('.sheet .rec-baja[data-rec-baja="Garrahan"]').count() == 0, f'{label}: con el neto corregido ya no avisa')
        page.keyboard.press('Escape'); page.wait_for_timeout(300)
        check(page.locator('#aviso-recibo').count() == 0, f'{label}: el Resumen tampoco')
        # vuelve a bajar: aviso + toast al guardar
        page.click('#ingresos-card [data-act=recibos]'); page.wait_for_selector('.sheet .rec-f')
        page.click('.sheet [data-rec-abrir="a2"]'); page.wait_for_selector('.sheet input[name=emp]')
        page.fill('.sheet input[name=neto]', '800000'); page.click('.sheet .actions .btn:has-text("Guardar")'); page.wait_for_selector('.sheet .rec-f')
        t = txt(page, '.toast')
        check('Recibo guardado · el neto es 20 % menor que el de octubre 2026' in t, f'{label}: el aviso de abajo lo dice «{t}»')
        page.keyboard.press('Escape'); page.wait_for_timeout(300)
        page.click('#aviso-recibo [data-act=rec-aviso-ok]'); page.wait_for_timeout(200)
        check(page.locator('#aviso-recibo').count() == 0 and get(page, 'meta')['recVistos'] == ['garrahan|2026-11|800000'], f'{label}: Entendido lo guarda en meta {get(page, "meta").get("recVistos")}')
        page.click('.toast-undo'); page.wait_for_timeout(200)
        check(page.locator('#aviso-recibo').count() == 1 and get(page, 'meta')['recVistos'] == [], f'{label}: Deshacer lo vuelve a mostrar')
        page.click('#aviso-recibo [data-act=rec-aviso-ok]'); page.wait_for_timeout(200)
        page.reload(); page.wait_for_selector('#app .card')
        check(page.locator('#aviso-recibo').count() == 0, f'{label}: después de recargar sigue oculto')
        page.evaluate("(async()=>{ config.recibos.find(r=>r.id==='a2').neto=700000; await saveAll(); render(); })()"); page.wait_for_timeout(200)
        check(page.locator('#aviso-recibo').count() == 1, f'{label}: si el neto cambia, se revisa de nuevo')
        c = get(page, 'config')
        check(len(c['recibos']) == len(antes['recibos']) and c['ingresos'] == antes['ingresos'] and get(page, 'meta')['schemaVersion'] == 5, f'{label}: no se pierde nada ni cambia el esquema')
        page.evaluate("PRIV.on=true; render()"); page.wait_for_timeout(100)
        check('880' not in txt(page, '#aviso-recibo') and '•••' in txt(page, '#aviso-recibo'), f'{label}: «Ocultar montos» también oculta el aviso')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def importar(b):
    """(v4.2) Importar varios recibos: lee empleador y mes del nombre, vista previa editable, repetidos, se suma a lo que había, Deshacer."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo de prueba', 'estimado': 500000, 'nota': ''}], 'gastos': [], 'presupuestos': {},
                       'recibos': [{'id': 'r0', 'emp': 'Hospital Prueba', 'mes': '2025-02', 'neto': '', 'nota': 'cargado a mano'}]},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [],
            'meta': {'schemaVersion': 5, 'appVersion': '4.1', 'vistoNovedades': ['4.1'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1796000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-12-04T10:00:00'
    pdf = lambda n, k=1: {'name': n, 'mimeType': 'application/pdf', 'buffer': b'%PDF-1.4\n% recibo inventado\n' * (20 + k)}
    archivos = [pdf('HospitalPruebaJunio2025.pdf', 1), pdf('HospitalPruebaJunio2025 2.pdf', 1), pdf('OBRA-OCT-2025-123.pdf', 2),
                pdf('20111111112-SEP-2025-999.pdf', 3), pdf('0001_20251001_20251031_001_1.pdf', 4), pdf('HospitalPruebaFebrero2025.pdf', 5),
                {'name': 'notas.txt', 'mimeType': 'text/plain', 'buffer': b'hola'}]
    print('\n== Importar recibos (v4.2): lectura de nombres')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    casos = {'GarrahanJunio2025.pdf': ['Garrahan', '2025-06'], 'GarrahanOctubre2025 (2).pdf': ['Garrahan', '2025-10'], 'GarrahanDiciembre20252.pdf': ['Garrahan', '2025-12'],
             'OBSBA-OCT-2025-82360846 (1).pdf': ['OBSBA', '2025-10'], 'obsba-FEB-2025-79642711.pdf': ['OBSBA', '2025-02'],
             '20332047311-SEP-2025-82281264.pdf': ['', '2025-09'], '0003_20251201_20251231_002_8648.pdf': ['', '2025-12'],
             'Recibo 2025-03.pdf': ['', '2025-03'], 'sueldo 04-2026.pdf': ['', '2026-04'], 'escaneo.pdf': ['', ''], 'HospitalCentralMayo2025.pdf': ['Hospital Central', '2025-05'],
             'Hospital Prueba setiembre de 2025.pdf': ['Hospital Prueba', '2025-09'], 'hospitalprueba-MAR-2026.pdf': ['Hospital Prueba', '2026-03']}
    for n, esp in casos.items():
        r = page.evaluate("([n, e]) => recLeerNombre(n, e)", [n, ['Hospital Prueba', 'Garrahan']])
        if n.startswith('Garrahan') or n.startswith('OBSBA') or n.startswith('obsba') or n[0].isdigit() or n.startswith('Recibo') or n.startswith('sueldo') or n.startswith('escaneo') or n.startswith('HospitalCentral'):
            r = page.evaluate("n => recLeerNombre(n, [])", n)
        check([r['emp'], r['mes']] == esp, f'lee «{n}» → {r}')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'importar {w} {theme}'
        print(f'\n== Importar recibos (v4.2) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        page.click('#ingresos-card [data-act=recibos]'); page.wait_for_selector('.sheet #rec-multi', state='attached')
        check('Importar varios' in txt(page, '.sheet .rec-imp-bar'), f'{label}: botón «Importar varios»')
        page.set_input_files('.sheet #rec-multi', archivos); page.wait_for_selector('.sheet .imp-lista')
        check(txt(page, '#sheet-title') == 'Importar recibos' and page.locator('.sheet .imp-f').count() == 7, f'{label}: lista con los 7 archivos')
        val = lambda i, k: page.input_value(f'.sheet [name={k}_{i}]')
        chk = lambda i: page.is_checked(f'.sheet [name=inc_{i}]')
        check(val(0, 'emp') == 'Hospital Prueba' and val(0, 'mes') == '2025-06' and chk(0), f'{label}: empleador conocido y mes leídos')
        check(not chk(1) and 'Repetido' in txt(page, '.sheet [data-imp-est="1"]'), f'{label}: el repetido viene destildado')
        check(val(2, 'emp') == 'OBRA' and val(2, 'mes') == '2025-10', f'{label}: mes abreviado')
        check(val(3, 'emp') == '' and val(3, 'mes') == '2025-09' and val(4, 'emp') == '' and val(4, 'mes') == '2025-10', f'{label}: sin empleador queda vacío, con el mes')
        check('Se suma al recibo' in txt(page, '.sheet [data-imp-est="5"]'), f'{label}: avisa que se suma al recibo sin archivo')
        check(page.is_disabled('.sheet [name=inc_6]') and 'No es PDF' in txt(page, '.sheet [data-imp-est="6"]'), f'{label}: el .txt no se importa')
        check('Importar 5' in txt(page, '.sheet .actions button[type=submit]') and 'en 3 recibos; a 2 les falta el empleador' in txt(page, '#imp-res'), f'{label}: resumen «{txt(page, "#imp-res")}»')
        page.click('.sheet .actions button[type=submit]'); page.wait_for_timeout(200)
        check(page.locator('.sheet .f-msg:not(.warn)').count() == 2 and len(get(page, 'config')['recibos']) == 1, f'{label}: pide los empleadores que faltan sin guardar nada')
        page.fill('#imp-emp-todos', 'Consultora de prueba'); page.click('.sheet [data-imp-todos]')
        check(val(3, 'emp') == 'Consultora de prueba' and val(4, 'emp') == 'Consultora de prueba' and val(2, 'emp') == 'OBRA', f'{label}: «Completar» llena solo los vacíos')
        page.uncheck('.sheet [name=inc_2]'); page.wait_for_timeout(50)
        check('Importar 4' in txt(page, '.sheet .actions button[type=submit]'), f'{label}: destildar descuenta')
        page.check('.sheet [name=inc_2]'); page.wait_for_timeout(400)
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja de importar {malos[:4]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'importar-{w}-{theme}.png'), full_page=True)
        page.click('.sheet .actions button[type=submit]'); page.wait_for_selector('#toast-undo')
        rs = get(page, 'config')['recibos']
        por = {(r['emp'], r['mes']): r for r in rs}
        check(len(rs) == 5 and ('Consultora de prueba', '2025-09') in por and ('Consultora de prueba', '2025-10') in por and ('OBRA', '2025-10') in por, f'{label}: 4 recibos nuevos {list(por)}')
        r0 = por[('Hospital Prueba', '2025-02')]
        check(r0['id'] == 'r0' and r0['nota'] == 'cargado a mano' and len(r0.get('adj', [])) == 1, f'{label}: el PDF se sumó al recibo que no tenía archivo')
        check(len(por[('Hospital Prueba', '2025-06')]['adj']) == 1, f'{label}: el repetido no se importó')
        aid = por[('OBRA', '2025-10')]['adj'][0]['id']; rid = por[('OBRA', '2025-10')]['id']
        check(page.evaluate(f"adjGet('{aid}').then(r => !!r && r.recibo === '{rid}' && r.mes === '2025-10')"), f'{label}: archivo en IndexedDB con su recibo')
        check('5 archivos importados' in txt(page, '#toast'), f'{label}: aviso «{txt(page, "#toast")}»')
        page.screenshot(path=str(SHOTS / f'importar-lista-{w}-{theme}.png'))
        page.click('#toast-undo'); page.wait_for_timeout(300)
        rs = get(page, 'config')['recibos']
        check(len(rs) == 1 and rs[0]['id'] == 'r0' and 'adj' not in rs[0] and rs[0]['nota'] == 'cargado a mano', f'{label}: Deshacer saca todo lo importado {rs}')
        # de nuevo, y queda después de recargar; volver a importar lo mismo avisa «Ya está cargado»
        page.set_input_files('.sheet #rec-multi', archivos[:1]); page.wait_for_selector('.sheet .imp-lista')
        page.click('.sheet .actions button[type=submit]'); page.wait_for_selector('#toast-undo')
        page.set_input_files('.sheet #rec-multi', archivos[:1]); page.wait_for_selector('.sheet .imp-lista')
        check(not chk(0) and 'Ya está cargado' in txt(page, '.sheet [data-imp-est="0"]'), f'{label}: lo ya cargado viene destildado')
        page.click('.sheet .actions button:has-text("Volver")'); page.wait_for_selector('.sheet .rec-f')
        page.keyboard.press('Escape'); page.reload(); page.wait_for_selector('.hero')
        rs = get(page, 'config')['recibos']
        check(len(rs) == 2 and page.evaluate(f"adjGet('{[r for r in rs if r['mes']=='2025-06'][0]['adj'][0]['id']}').then(r => !!r)"), f'{label}: sigue después de recargar')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def servicios(b):
    """(v4.6, ítem 28) Consumo y costo por servicio mes a mes: solo lee historial y mes, sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def g(i, n, m, c='servicios', **kw): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': c, 'vence': 10, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False, **kw}
    def hh(mes, reales, fact=None): return {'mesLabel': mes, 'ingresos': 500000, 'gastos': 100000, 'ahorro': 400000, 'guardado': '2026-11-01T10:00:00.000Z',
                                          'detalle': {'porCat': {'servicios': 1}, 'reales': reales, **({'facturas': fact} if fact else {})}}
    gs = [g('ga', 'Luz de prueba', 40000, unidad='kWh'), g('gb', 'Internet de prueba', 20000), g('gc', 'Seguro de prueba', 60000, 'transporte'), g('gd', 'Gas de prueba', 9000)]
    hist = [hh('Octubre 2026', {'ga': 38000, 'gb': 20000, 'gc': 60000}, {'ga': {'nombre': 'Luz de prueba', 'unidad': 'kWh', 'consumo': 230, 'monto': 38000}}),
            hh('Septiembre 2026', {'ga': 35000, 'gb': 18000}, {'ga': {'nombre': 'Luz de prueba', 'unidad': 'kWh', 'consumo': 250, 'monto': 35000}}),
            hh('Julio 2026', {'ga': 30000, 'gd': 8000})]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo de prueba', 'estimado': 500000, 'nota': ''}], 'gastos': gs, 'presupuestos': {}, 'recibos': []},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'ga': {'real': 41000, 'pagado': False, 'fact': {'consumo': 200}}, 'gb': {'real': '', 'pagado': False},
                        'gc': {'real': '', 'pagado': False}, 'gd': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': hist,
            'meta': {'schemaVersion': 5, 'appVersion': '4.5', 'vistoNovedades': ['4.5'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'servicios {w} {theme}'
        print(f'\n== Servicios mes a mes (v4.6) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        antes = {k: get(page, k) for k in ('config', 'current', 'history')}
        s_ = page.evaluate("servSerie('ga')")
        check([m['mes'] for m in s_['meses']] == ['2026-07', '2026-08', '2026-09', '2026-10', '2026-11'], f'{label}: meses de julio a noviembre con agosto vacío {[m["mes"] for m in s_["meses"]]}')
        check([m['monto'] for m in s_['meses']] == [30000, None, 35000, 38000, 41000] and [m['consumo'] for m in s_['meses']] == [None, None, 250, 230, 200] and s_['unidad'] == 'kWh', f'{label}: costo del historial y del mes, consumo de las facturas')
        check(page.evaluate("servSerie('gc').costos.length") == 1 and page.evaluate("servSerie('gb').consumos.length") == 0, f'{label}: un solo mes / sin consumo')
        # Análisis del mes
        page.click('#app [data-act=analisis]'); page.wait_for_selector('.sheet [data-key=serv]')
        check(page.locator('.sheet .serv-g').count() == 2, f'{label}: solo servicios con 2+ meses (no el seguro: no es servicio; no el gas: un solo mes) {page.locator(".sheet .serv-g").count()}')
        nombres = page.locator('.sheet .serv-g h4').all_inner_texts()
        check([n.split('\n')[0].replace('Factura', '').strip() for n in nombres] == ['Internet de prueba', 'Luz de prueba'], f'{label}: orden alfabético {nombres}')
        luz = '.sheet .serv-g[data-key=sv-ga]'
        check(page.locator(f'{luz} svg rect:not(.hit)').count() == 4 and page.locator(f'{luz} svg path').count() == 1 and page.locator(f'{luz} svg rect.hit').count() == 4, f'{label}: 4 barras, línea de consumo y 4 zonas tocables')
        d = page.get_attribute(f'{luz} svg path', 'd')
        check(d.count('M') == 1 and d.count('L') == 2, f'{label}: línea de consumo de 3 meses «{d}»')
        r = txt(page, f'{luz} .serv-res')
        check('Último costo: $ 41.000 (Nov 2026) · ▲ 7,9 % vs Oct 2026 · promedio $ 36.000' in r, f'{label}: costo «{r}»')
        check('Consumo: 200 kWh (Nov 2026) · ▼ 13 % vs Oct 2026' in r and 'Costo por kWh: $ 205 (antes $ 165 · ▲ 24,1 %)' in r, f'{label}: consumo y costo por unidad «{r}»')
        check(page.locator(f'{luz} .serv-res .sube').count() == 2 and page.locator(f'{luz} .serv-res .baja').count() == 1, f'{label}: suba en rojo y baja en verde')
        check('Consumo (kWh)' in txt(page, f'{luz} .serv-ley') and 'Consumo' not in txt(page, '.sheet .serv-g[data-key=sv-gb] .serv-ley'), f'{label}: leyenda de consumo solo si hay consumo')
        ib = txt(page, '.sheet .serv-g[data-key=sv-gb] .serv-res')
        check('Último costo: $ 20.000 (Oct 2026) · ▲ 11,1 % vs Sep 2026' in ib and 'Consumo' not in ib, f'{label}: servicio sin factura usa los reales «{ib}»')
        aria = page.get_attribute(f'{luz} svg', 'aria-label').replace('\xa0', ' ')
        check('de Julio 2026 a Noviembre 2026' in aria and 'Nov 2026 $ 41.000 y 200 kWh' in aria, f'{label}: descripción accesible «{aria}»')
        page.wait_for_timeout(400)
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Análisis {malos[:3]}')
        no_hscroll(page, w, label)
        page.locator(luz).scroll_into_view_if_needed()
        page.screenshot(path=str(SHOTS / f'servicios-analisis-{w}-{theme}.png'))
        page.locator(f'{luz} svg rect.hit').first.dispatch_event('click'); page.wait_for_timeout(200)
        check('Julio 2026: $ 30.000' in txt(page, '#toast'), f'{label}: tocar una barra muestra el mes ({txt(page, "#toast")!r})')
        page.click(f'{luz} [data-act=serv-fact]'); page.wait_for_selector('.sheet #fact-evo')
        check(txt(page, '#sheet-title') == 'Factura de Luz de prueba' and page.locator('.sheet #fact-evo .serv-evo').count() == 1 and 'mes a mes' in txt(page, '.sheet #fact-evo').lower(), f'{label}: «Factura» abre la hoja con el gráfico')
        page.wait_for_timeout(400)
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja de la factura {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'servicios-factura-{w}-{theme}.png'))
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        page.click('#app .row-main[data-act=edit-gasto][data-id=gc]'); page.wait_for_selector('.sheet #ir-fact'); page.click('.sheet #ir-fact'); page.wait_for_selector('.sheet [name=consumo]')
        check('Con dos meses cargados' in txt(page, '.sheet #fact-evo') and page.locator('.sheet #fact-evo svg').count() == 0, f'{label}: con un solo mes, pista en vez de gráfico')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        for k, v in antes.items():
            check(get(page, k) == v, f'{label}: no cambia {k}')
        check(get(page, 'meta')['schemaVersion'] == page.evaluate('SCHEMA_VERSION'), f'{label}: sin cambio de esquema')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    print('\n== Servicios mes a mes (v4.6): casos')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    r = page.evaluate("""(()=>{ const H=[]; for(let i=0;i<20;i++){ const y=2025+Math.floor(i/12), m=i%12; H.push({mesLabel:`${MESES[m]} ${y}`, detalle:{reales:{gb:1000+i}}}); }
        const h0=hist; hist=H.reverse(); const s=servSerie('gb'); hist=h0; return {n:s.meses.length, prim:s.meses[0].mes, ult:s.meses.at(-1).mes}; })()""")
    check(r['n'] == 12 and r['ult'] == '2026-08' and r['prim'] == '2025-09', f'hasta 12 meses, del último con datos hacia atrás (el mes abierto sin real no cuenta) {r}')
    check(page.evaluate("hist.push({mesLabel:'cualquier cosa', detalle:{reales:{ga:1}}}); servSerie('ga').meses.length") == 5, 'un mes con nombre raro se ignora')
    page.evaluate("PRIV.on=true")
    bl = page.evaluate("servEvoBloque('ga')").replace('\xa0', ' ')
    check('$ •••' in bl and '41.000' not in bl and '(montos ocultos)' in bl, 'con «Ocultar montos» no muestra cifras ni en la descripción')
    page.evaluate("PRIV.on=false; config.gastos=config.gastos.filter(x=>x.categoria!=='servicios')")
    check(page.evaluate("servCard()") == '', 'sin servicios no hay tarjeta')
    check(not errs, f'sin errores {errs}'); ctx.close()

def tickets(b):
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    mov = lambda page, i: next(m for m in get(page, 'current')['movimientos'] if m['id'] == i)
    PDF = {'name': 'ticket-super.pdf', 'mimeType': 'application/pdf', 'buffer': b'%PDF-1.4\n% ticket inventado para pruebas\n' * 40}
    PNG = {'name': 'foto-nafta.png', 'mimeType': 'image/png', 'buffer': bytes.fromhex('89504e470d0a1a0a0000000d4948445200000001000000010806000000') + b'\0' * 3000}
    gs = [{'id': 'ga', 'nombre': 'Luz de prueba', 'estimado': 30000, 'categoria': 'servicios', 'vence': 20, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}]
    movs = [{'id': 'm1', 'desc': 'Supermercado de prueba', 'monto': 45000, 'categoria': 'comida', 'fecha': '2026-11-12', 'ts': 1},
            {'id': 'm2', 'desc': 'Nafta de prueba', 'monto': 30000, 'categoria': 'transporte', 'fecha': '2026-11-14', 'ts': 2, 'adj': [{'nombre': 'sin id'}]},
            {'id': 'm3', 'desc': 'Farmacia de prueba', 'monto': 12000, 'categoria': 'salud', 'fecha': '2026-11-10', 'ts': 3, 'adj': [{'id': 'yy', 'nombre': 'viejo.jpg', 'tipo': 'image/jpeg', 'tam': 4096, 'fecha': 'mal'}]}]
    hist = [{'mesLabel': 'Octubre 2026', 'ingresos': 500000, 'gastos': 100000, 'ahorro': 400000, 'guardado': '2026-11-01T10:00:00Z',
             'detalle': {'porCat': {'comida': 1}, 'fijos': 1, 'variables': 1, 'pagados': 0, 'items': 1,
                         'adjuntos': {'m-viejo': {'nombre': 'Ticket · Supermercado de prueba', 'mov': True, 'l': [{'id': 'hx', 'nombre': 'octubre.pdf', 'tipo': 'application/pdf', 'tam': 1000, 'fecha': '2026-10-20'}]}}}}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs, 'presupuestos': {}},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'ga': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': movs},
            'history': hist,
            'meta': {'schemaVersion': 5, 'appVersion': '4.6', 'vistoNovedades': ['4.6'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'tickets {w} {theme}'
        print(f'\n== Tickets de movimientos (v4.7, ítem 30) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        c = get(page, 'current')['movimientos']
        check('adj' not in c[1] and c[2].get('adj') == [{'id': 'yy', 'nombre': 'viejo.jpg', 'tipo': 'image/jpeg', 'tam': 4096, 'fecha': '2026-11-15'}] and 'adj' not in c[0], f'{label}: referencias inválidas se limpian {c}')
        check([m['monto'] for m in c] == [45000, 30000, 12000] and get(page, 'meta')['schemaVersion'] == page.evaluate('SCHEMA_VERSION') == 5, f'{label}: datos y esquema intactos')
        page.click('.nav [data-tab=movimientos]'); page.wait_for_timeout(150)
        check(page.locator('#app .mov-pista').count() == 0, f'{label}: sin pista si ya hay algún ticket')
        check(page.get_attribute('#app [data-key=m-m3] .tag[title="Con ticket"]', 'title') == 'Con ticket' and page.locator('#app [data-key=m-m1] .tag[title]').count() == 0, f'{label}: clip solo en el que tiene ticket')
        page.click('#app .row-main[data-act=mov-ver][data-id=m3]'); page.wait_for_selector('.sheet [data-adj-ver]')
        page.click('.sheet [data-adj-ver]'); page.wait_for_timeout(200)
        check('no está en este dispositivo' in txt(page, '.sheet #adj-msg'), f'{label}: avisa si el ticket no está en el dispositivo')
        page.keyboard.press('Escape'); page.wait_for_timeout(120)
        # con teclado: Enter sobre la fila abre la hoja
        page.focus('#app .row-main[data-act=mov-ver][data-id=m1]'); page.keyboard.press('Enter'); page.wait_for_selector('.sheet #adj-bloque')
        sh = txt(page, '.sheet')
        check(txt(page, '#sheet-title') == 'Supermercado de prueba' and '$ 45.000' in sh and 'Comida' in sh and 'Adjuntar ticket' in sh and 'ticket de esta compra' in sh and 'Tickets' in sh, f'{label}: hoja del movimiento con monto, fecha, categoría y «Adjuntar ticket» ({sh[:160]!r})')
        page.set_input_files('.sheet #adj-file', files=[{'name': 'notas.txt', 'mimeType': 'text/plain', 'buffer': b'hola'}]); page.wait_for_timeout(200)
        check('Elegí una foto o un PDF' in txt(page, '.sheet #adj-msg') and 'adj' not in mov(page, 'm1'), f'{label}: rechaza otro tipo')
        page.set_input_files('.sheet #adj-file', files=[PDF]); page.wait_for_timeout(400)
        a = mov(page, 'm1').get('adj', [])
        check(len(a) == 1 and a[0]['nombre'] == 'ticket-super.pdf' and a[0]['fecha'] == '2026-11-15' and a[0]['tam'] == len(PDF['buffer']), f'{label}: referencia en el movimiento {a}')
        check(page.evaluate(ADJ_READ, a[0]['id']) == {'nombre': 'ticket-super.pdf', 'tipo': 'application/pdf', 'n': len(PDF['buffer']), 'gasto': 'm-m1'}, f'{label}: archivo en IndexedDB con gasto m-m1')
        check('Ticket adjuntado' in txt(page, '#toast') and 'ticket-super.pdf' in txt(page, '.sheet .adj-list') and page.evaluate("document.activeElement && document.activeElement.dataset.adjVer") == a[0]['id'], f'{label}: aviso, lista y foco en «Ver»')
        check([m['monto'] for m in get(page, 'current')['movimientos']] == [45000, 30000, 12000] and len(get(page, 'current')['movimientos']) == 3, f'{label}: adjuntar no cambia montos')
        page.click('#toast-undo'); page.wait_for_timeout(400)
        check('adj' not in mov(page, 'm1') and page.evaluate(ADJ_READ, a[0]['id']) is None and page.locator('.sheet .adj-list').count() == 0, f'{label}: Deshacer el adjunto')
        page.set_input_files('.sheet #adj-file', files=[PDF]); page.wait_for_timeout(400)
        page.set_input_files('.sheet #adj-file', files=[PNG]); page.wait_for_timeout(400)
        a = mov(page, 'm1')['adj']
        check([x['nombre'] for x in a] == ['ticket-super.pdf', 'foto-nafta.png'] and 'Adjuntar otro' in txt(page, '.sheet .adj-add'), f'{label}: dos tickets')
        page.click(f'.sheet [data-adj-ver="{a[0]["id"]}"]'); page.wait_for_selector('.sheet .vis')
        check(txt(page, '#sheet-title') == 'Comprobante de Ticket · Supermercado de prueba', f'{label}: visor ({txt(page, "#sheet-title")!r})')
        with page.expect_download() as dl:
            page.click('.sheet .actions button:has-text("Descargar")')
        check(dl.value.suggested_filename == '2026-11 Ticket Supermercado de prueba.pdf', f'{label}: descarga ordenada ({dl.value.suggested_filename})')
        page.click('.sheet .actions button:has-text("Volver")'); page.wait_for_selector('.sheet #adj-bloque'); page.wait_for_timeout(150)
        check(txt(page, '#sheet-title') == 'Supermercado de prueba' and page.evaluate("document.activeElement && document.activeElement.dataset.adjVer") == a[0]['id'], f'{label}: Volver a la hoja del movimiento con el foco en el mismo')
        page.mouse.move(5, 5); page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja del movimiento {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'tickets-hoja-{w}-{theme}.png'))
        page.click(f'.sheet [data-adj-quitar="{a[1]["id"]}"]'); page.wait_for_timeout(300)
        check([x['nombre'] for x in mov(page, 'm1')['adj']] == ['ticket-super.pdf'] and 'Ticket quitado' in txt(page, '#toast'), f'{label}: Quitar')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check([x['nombre'] for x in mov(page, 'm1')['adj']] == ['ticket-super.pdf', 'foto-nafta.png'] and 'Ticket recuperado' in txt(page, '#toast'), f'{label}: Deshacer el quitar')
        page.keyboard.press('Escape'); page.wait_for_timeout(150)
        check(page.get_attribute('#app [data-key=m-m1] .tag[title="2 tickets"]', 'title') == '2 tickets', f'{label}: la fila muestra el clip con 2')
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en Movimientos {malos[:3]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'tickets-lista-{w}-{theme}.png'), full_page=True)
        # archivo de comprobantes: tickets del mes y del historial, agrupados por descripción
        arch = page.evaluate("archivoAdj().map(e=>[e.gid, e.gasto, e.mk, e.a.nombre])")
        sup = [e for e in arch if e[1] == 'Ticket · Supermercado de prueba']
        check(len(sup) == 3 and len({e[0] for e in sup}) == 1 and sorted(e[2] for e in sup) == ['2026-10', '2026-11', '2026-11'], f'{label}: archivo junta tickets del mes y del historial por descripción {arch}')
        page.evaluate("sheetComprobantes()"); page.wait_for_selector('.sheet #arch-lista')
        page.fill('.sheet #arch-q', 'ticket super'); page.wait_for_timeout(150)
        check(txt(page, '.sheet #arch-res') == '3 de 4' and 'Ticket · Supermercado de prueba' in txt(page, '.sheet #arch-lista'), f'{label}: buscador encuentra los tickets ({txt(page, ".sheet #arch-res")!r})')
        page.fill('.sheet #arch-q', ''); page.keyboard.press('Escape'); page.wait_for_timeout(150)
        # borrar el movimiento: el archivo se borra recién al vencer el Deshacer; Deshacer lo devuelve con sus tickets
        page.click('#app [data-act=del-mov][data-id=m1]'); page.wait_for_timeout(300)
        check(page.evaluate(ADJ_READ, a[0]['id']) is not None, f'{label}: al borrar, el archivo sigue mientras se puede deshacer')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check(len(mov(page, 'm1')['adj']) == 2, f'{label}: Deshacer el borrado devuelve los tickets')
        if w == 390:
            page.click('#app [data-act=del-mov][data-id=m1]'); page.wait_for_timeout(8300)
            check(page.evaluate(ADJ_READ, a[0]['id']) is None and page.evaluate(ADJ_READ, a[1]['id']) is None, f'{label}: borrado el movimiento, al vencer el Deshacer se borran sus archivos')
            page.click('#toast-undo') if page.locator('#toast-undo:visible').count() else None
            page.evaluate("current.movimientos.push({id:'m1', desc:'Supermercado de prueba', monto:45000, categoria:'comida', fecha:'2026-11-12', ts:1}); saveAll().then(render)"); page.wait_for_timeout(200)
            page.click('#app .row-main[data-act=mov-ver][data-id=m1]'); page.wait_for_selector('.sheet #adj-file')
            page.set_input_files('.sheet #adj-file', files=[PDF]); page.wait_for_timeout(400); page.keyboard.press('Escape'); page.wait_for_timeout(150)
        ids = [x['id'] for x in mov(page, 'm1')['adj']]
        page.reload(); page.wait_for_selector('.hero')
        check([x['id'] for x in mov(page, 'm1')['adj']] == ids and all(page.evaluate(ADJ_READ, i) for i in ids), f'{label}: se recuerda al recargar')
        # repetir no copia los tickets
        page.click('.nav [data-tab=movimientos]'); page.wait_for_timeout(150)
        page.click('#app [data-act=rep-mov][data-id=m1]'); page.wait_for_timeout(300)
        nuevo = get(page, 'current')['movimientos'][-1]
        check(nuevo['desc'] == 'Supermercado de prueba' and 'adj' not in nuevo, f'{label}: «Repetir» no copia los tickets')
        page.click('[data-act=cerrar-mes] >> visible=true'); page.wait_for_selector('.sheet'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
        h0 = get(page, 'history')[0]['detalle'].get('adjuntos', {})
        check(set(h0) == {'m-m1', 'm-m3'} and h0['m-m1']['nombre'] == 'Ticket · Supermercado de prueba' and [x['id'] for x in h0['m-m1']['l']] == ids, f'{label}: al cerrar el mes los tickets quedan en el historial {list(h0)}')
        check(get(page, 'current')['movimientos'] == [] and page.evaluate(ADJ_READ, ids[0]) is not None, f'{label}: mes nuevo sin movimientos y el archivo se conserva')
        check(len([e for e in page.evaluate("archivoAdj().map(e=>e.gasto)") if e == 'Ticket · Supermercado de prueba']) == len(ids) + 1, f'{label}: siguen en el archivo después de cerrar')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    print('\n== Tickets: pista y sin IndexedDB')
    seed2 = {**seed, 'current': {**seed['current'], 'movimientos': movs[:1]}, 'history': []}
    ctx, page, errs = new_page(b, 390, 844, seed=seed2, fecha=F)
    page.click('.nav [data-tab=movimientos]'); page.wait_for_timeout(150)
    check('Tocá un movimiento para guardar la foto del ticket' in txt(page, '#app .mov-pista'), 'pista si no hay tickets')
    check(not errs, f'sin errores {errs}'); ctx.close()
    ctx = b.new_context(viewport={'width': 390, 'height': 844})
    ctx.add_init_script("Object.defineProperty(window, 'indexedDB', {get(){ return undefined; }})")
    page = ctx.new_page(); errs = []; page.on('pageerror', lambda e: errs.append(str(e)))
    page.goto(URL); page.wait_for_selector('.hero')
    page.evaluate("current.movimientos.push({id:'mz', desc:'Kiosco', monto:1000, categoria:'comida', fecha:todayISO(), ts:1}); render()")
    page.click('.nav [data-tab=movimientos]'); page.wait_for_timeout(150)
    page.click('#app .row-main[data-act=mov-ver][data-id=mz]'); page.wait_for_selector('.sheet #adj-bloque')
    check('no deja guardar archivos' in page.inner_text('.sheet #adj-bloque') and page.locator('.sheet #adj-file').count() == 0, 'sin IndexedDB lo explica y no ofrece adjuntar ticket')
    check(not errs, f'sin errores {errs}'); ctx.close()

def facturas_serv(b):
    print('\n== Facturas de servicios por enlace (v4.7.1)')
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    def g(i, n, m, c='servicios'): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': c, 'vence': '', 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}
    gs = [g('gx', 'Gastos mensuales del Garrahan', 0, 'otros'), g('ga', 'Gas', 100000), g('tm', 'Telefonía Móvil', 50000), g('lz', 'Luz', 100000)]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 1000000, 'nota': ''}], 'gastos': gs, 'presupuestos': {}, 'ajusteDic26': 'si'},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {x['id']: {'real': '', 'pagado': False} for x in gs}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [], 'meta': {'schemaVersion': 5, 'appVersion': '4.7', 'vistoNovedades': ['4.7'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1796100000000, 'base': 0, 'pospuesto': None}}}
    def doc(clave, pesos, **kw): return {'id': f'2026-12-{clave}', 'mes': '2026-12', 'clave': clave, 'concepto': clave, 'cuenta': 'Prueba', 'pesos': pesos, 'usd': 0, 'percepcion': 0, 'vence': '2026-12-18', 'fuente': 'Prueba', **kw}
    paq = {'v': 1, 'titulo': 'Facturas de prueba', 'fechaPago': '2026-12-02', 'pagados': [],
           'docs': [doc('gas', 55003.08, pagado=True), doc('movil', 41234.5, pagado=True, fechaPago='2026-12-05'), doc('luz', 30000)]}
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha='2026-12-10T10:00:00')
    page.goto(paquete_url(paq)); page.reload(); page.wait_for_selector('.sheet .paq-l')
    lis = page.evaluate("[...document.querySelectorAll('.sheet .paq-l li')].map(l=>l.innerText.replace(/\\u00a0/g,' '))")
    check(any(l.startswith('Gas') and '$ 55.003,08' in l and 'pagado' in l for l in lis) and any('Telefonía Móvil' in l for l in lis) and any(l.startswith('Luz') and 'pagado' not in l for l in lis) and not any('Garrahan' in l or 'no encontré' in l for l in lis), f'gas, móvil y luz con su gasto (no «Gastos…») {lis}')
    page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
    c = get(page, 'current')['gastos']
    check(c['ga']['real'] == 55003.08 and c['ga']['pagado'] is True and c['ga']['fechaPago'] == '2026-12-10', f'gas: monto real y pagado (sin fecha → hoy) {c["ga"]}')
    check(c['tm']['real'] == 41234.5 and c['tm']['pagado'] is True and c['tm']['fechaPago'] == '2026-12-05', f'móvil: monto real y fecha de pago del documento {c["tm"]}')
    check(c['lz']['real'] == 30000 and c['lz']['pagado'] is False and c['gx']['real'] == '' and c['gx']['pagado'] is False, f'luz sin pagar y «Gastos mensuales del Garrahan» intacto {c["lz"]} {c["gx"]}')
    check(not errs, f'sin errores {errs}'); ctx.close()

def espacio(b):
    """(v4.8, ítem 31) Espacio usado: desglose, liberar comprobantes y tickets viejos (con Deshacer), sueltos, recibos intactos."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def g(i, n): return {'id': i, 'nombre': n, 'estimado': 10000, 'categoria': 'servicios', 'vence': 10, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}
    def a(i, n, f, tam=40000): return {'id': i, 'nombre': n, 'tipo': 'application/pdf', 'tam': tam, 'fecha': f}
    def h(mes, adj): return {'mesLabel': mes, 'ingresos': 500000, 'gastos': 300000, 'ahorro': 200000, 'guardado': '2026-11-01T10:00:00.000Z', 'detalle': {'porCat': {}, 'reales': {}, 'adjuntos': adj}}
    hist = [h('Octubre 2026', {'ga': {'nombre': 'Luz inventada', 'l': [a('h1', 'luz-oct.pdf', '2026-10-10')]}}),
            h('Noviembre 2025', {'ga': {'nombre': 'Luz inventada', 'l': [a('h2', 'luz-nov25.pdf', '2025-11-10')]}}),
            h('Enero 2025', {'m-x': {'nombre': 'Ticket · Súper inventado', 'mov': True, 'l': [a('t1', 'ticket.pdf', '2025-01-05')]}}),
            h('Marzo 2024', {'ga': {'nombre': 'Luz inventada', 'l': [a('h3', 'luz-mar24.pdf', '2024-03-10')]}})]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 500000, 'nota': ''}], 'gastos': [g('ga', 'Luz inventada')], 'presupuestos': {},
                       'recibos': [{'id': 'rc1', 'emp': 'Empleo A', 'mes': '2024-01', 'neto': 100, 'nota': '', 'adj': [a('r1', 'recibo.pdf', '2024-02-01')]}]},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {'ga': {'real': '', 'pagado': False, 'adj': [a('c1', 'luz-dic.pdf', '2026-12-05')]}},
                        'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': hist,
            'meta': {'schemaVersion': 5, 'appVersion': '4.7.1', 'vistoNovedades': ['4.7.1'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1796900000000, 'base': 0, 'pospuesto': None}}}
    PUT = """async ids => { for (const id of ids) await adjPut(id, {nombre:id+'.pdf', tipo:'application/pdf', datos:new Uint8Array(40000).fill(65).buffer, gasto:'ga', mes:'', fecha:'2026-12-01'}); return true; }"""
    KEYS = "adjClaves().then(s => [...s].sort())"
    for w, hh, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'espacio {w} {theme}'
        print(f'\n== Espacio usado (v4.8) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed, fecha='2026-12-11T10:00:00')
        page.evaluate(PUT, ['c1', 'h1', 'h2', 'h3', 't1', 'r1', 's1'])
        antes = [get(page, k) for k in ('config', 'current', 'history')]
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet')
        check('Espacio usado' in txt(page, '[data-run=espacio]'), f'{label}: opción en el menú')
        page.click('[data-run=espacio]'); page.wait_for_selector('.sheet .esp-list')
        check(txt(page, '#sheet-title') == 'Espacio usado', f'{label}: abre la hoja')
        lista = txt(page, '.sheet .esp-list')
        check('Datos' in lista and '4 archivos' in lista and '1 archivo' in lista and 'Recibos de sueldo' in lista, f'{label}: desglose por tipo')
        check('Archivos sueltos' in lista, f'{label}: muestra los sueltos')
        check('3 archivos' in txt(page, '#esp-prev') and 'Marzo 2024' in txt(page, '#esp-prev'), f'{label}: vista previa con 1 año ({txt(page, "#esp-prev")[:60]})')
        page.click('.sheet .esp-edad label:has(input[value="24"])'); page.wait_for_timeout(80)
        check('1 archivo' in txt(page, '#esp-prev') and 'Marzo 2024' in txt(page, '#esp-prev'), f'{label}: con 2 años, solo el de 2024')
        no_hscroll(page, w, label)
        page.wait_for_timeout(350); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'espacio-{w}-{theme}.png'))
        page.click('#esp-liberar'); page.wait_for_selector('.sheet .esp-msg')
        check('se liberaron' in txt(page, '.sheet .esp-msg'), f'{label}: mensaje al liberar')
        check(page.evaluate(KEYS) == ['c1', 'h1', 'h2', 'r1', 's1', 't1'], f'{label}: borra solo el de 2024')
        check('h3' in (get(page, 'meta').get('liberados') or {}), f'{label}: anota el liberado en meta')
        page.click('#toast-undo'); page.wait_for_timeout(400)
        check(page.evaluate(KEYS) == ['c1', 'h1', 'h2', 'h3', 'r1', 's1', 't1'], f'{label}: Deshacer lo devuelve')
        check('h3' not in (get(page, 'meta').get('liberados') or {}), f'{label}: Deshacer saca la marca')
        page.click('.sheet .esp-edad label:has(input[value="12"])'); page.wait_for_timeout(80)
        page.click('#esp-liberar'); page.wait_for_selector('.sheet .esp-msg'); page.wait_for_timeout(150)
        check(page.evaluate(KEYS) == ['c1', 'h1', 'r1', 's1'], f'{label}: con 1 año libera 3 (recibo y mes abierto intactos)')
        check(page.locator('#esp-liberar[disabled]').count() == 1, f'{label}: ya no queda nada para liberar')
        page.click('#esp-sueltos'); page.wait_for_timeout(400)
        check(page.evaluate(KEYS) == ['c1', 'h1', 'r1'], f'{label}: borra el suelto')
        check([get(page, k) for k in ('config', 'current', 'history')] == antes, f'{label}: no cambia ningún dato')
        page.screenshot(path=str(SHOTS / f'espacio-despues-{w}-{theme}.png'))
        page.keyboard.press('Escape'); page.wait_for_timeout(100)
        page.click('.appbar [data-act=menu]'); page.click('[data-run=comprobantes]'); page.wait_for_selector('.sheet #arch-lista .arch-g')
        check('Liberado el' in txt(page, '.sheet [data-arch=h2]') and page.locator('.sheet [data-arch=h2] [data-arch-ver]').count() == 0, f'{label}: el Archivo dice «Liberado»')
        check('No está en este dispositivo' not in txt(page, '.sheet #arch-lista'), f'{label}: ninguno figura como «no está»')
        page.click('.sheet [data-run=espacio]'); page.wait_for_selector('.sheet .esp-list')
        check(txt(page, '#sheet-title') == 'Espacio usado', f'{label}: enlace desde el Archivo')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    # recarga: la marca sobrevive y los datos viejos sin meta.liberados no fallan
    ctx, page, errs = new_page(b, 390, 844, seed={**seed, 'meta': {**seed['meta'], 'liberados': {'h2': '2026-12-01', 'x': 'mal', 'y': None}}}, fecha='2026-12-11T10:00:00')
    check(page.evaluate("JSON.stringify(ui.liberados)") == '{"h2":"2026-12-01"}', 'meta.liberados se limpia al abrir')
    check(not errs, f'sin errores {errs}'); ctx.close()

def respaldo_completo(b):
    """(v4.9, ítem 32) Respaldo completo: datos + comprobantes, tickets y recibos; restaurar devuelve los archivos."""
    import base64
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def g(i, n): return {'id': i, 'nombre': n, 'estimado': 10000, 'categoria': 'servicios', 'vence': 10, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}
    def a(i, n, f, tam=40000): return {'id': i, 'nombre': n, 'tipo': 'application/pdf', 'tam': tam, 'fecha': f}
    def h(mes, adj): return {'mesLabel': mes, 'ingresos': 500000, 'gastos': 300000, 'ahorro': 200000, 'guardado': '2026-11-01T10:00:00.000Z', 'detalle': {'porCat': {}, 'reales': {}, 'adjuntos': adj}}
    hist = [h('Octubre 2026', {'ga': {'nombre': 'Luz inventada', 'l': [a('h1', 'luz-oct.pdf', '2026-10-10'), a('h2', 'luz-oct-2.pdf', '2026-10-12')]}}),
            h('Enero 2025', {'m-x': {'nombre': 'Ticket · Súper inventado', 'mov': True, 'l': [a('t1', 'ticket.pdf', '2025-01-05')]}})]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 500000, 'nota': ''}], 'gastos': [g('ga', 'Luz inventada')], 'presupuestos': {},
                       'recibos': [{'id': 'rc1', 'emp': 'Empleo A', 'mes': '2026-01', 'neto': 100, 'nota': '', 'adj': [a('r1', 'recibo.pdf', '2026-02-01')]}]},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {'ga': {'real': 12345, 'pagado': True, 'adj': [a('c1', 'luz-dic.pdf', '2026-12-05')]}},
                        'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': hist,
            'meta': {'schemaVersion': 5, 'appVersion': '4.8', 'vistoNovedades': ['4.8'], 'bienvenida': 'vista', 'liberados': {'h2': '2026-12-01'},
                     'respaldo': {'ultimo': 1796900000000, 'base': 0, 'pospuesto': None}}}
    PUT = """async ids => { for (const id of ids) await adjPut(id, {nombre:id+'.pdf', tipo:'application/pdf', datos:new Uint8Array(40000).fill(id.charCodeAt(0)).buffer, gasto:'ga', mes:'2026-12', fecha:'2026-12-01'}); return true; }"""
    KEYS = "adjClaves().then(s => [...s].sort())"
    bajado = None
    for w, hh, theme in [(390, 844, 'light'), (1280, 900, 'dark')]:
        label = f'respaldo completo {w} {theme}'
        print(f'\n== Respaldo completo (v4.9) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed, fecha='2026-12-12T10:00:00')
        page.evaluate(PUT, ['c1', 'h1', 't1', 'r1'])
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet')
        check('Respaldo completo' in txt(page, '[data-run=completo]'), f'{label}: opción en el menú')
        check('también el completo' in txt(page, '[data-run=restore]'), f'{label}: Restaurar avisa que acepta el completo')
        page.click('[data-run=completo]'); page.wait_for_selector('.sheet .rc-tot')
        check(txt(page, '#sheet-title') == 'Respaldo completo', f'{label}: abre la hoja')
        lista = txt(page, '.sheet .rc-list')
        check('Comprobantes de gastos fijos\n2' in lista or ('Comprobantes' in lista and '2' in lista), f'{label}: cuenta comprobantes ({lista!r})')
        check('Tickets' in lista and 'Recibos de sueldo' in lista, f'{label}: tickets y recibos')
        check('4 archivos' in txt(page, '.sheet .rc-tot'), f'{label}: 4 archivos en el total')
        check('1 archivo no va' in txt(page, '.sheet .rc-faltan') and 'liberado' in txt(page, '.sheet .rc-faltan'), f'{label}: avisa el liberado que no va')
        no_hscroll(page, w, label)
        page.wait_for_timeout(350); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'respaldo-completo-{w}-{theme}.png'))
        with page.expect_download() as dl:
            page.click('.sheet .actions button:has-text("Descargar respaldo completo")')
        check(dl.value.suggested_filename == 'control-mensual-respaldo-completo-2026-12-12.json', f'{label}: nombre del archivo ({dl.value.suggested_filename})')
        d = json.loads(pathlib.Path(dl.value.path()).read_text(encoding='utf-8'))
        check(d.get('version') == 3 and d.get('completo') is True and d['config'] and d['current']['gastos']['ga']['real'] == 12345, f'{label}: lleva los datos')
        check(sorted(d.get('adjuntos', {})) == ['c1', 'h1', 'r1', 't1'], f'{label}: lleva los 4 archivos ({sorted(d.get("adjuntos", {}))})')
        raw = base64.b64decode(d['adjuntos']['t1']['datos64'])
        check(len(raw) == 40000 and raw[:3] == b'ttt' and d['adjuntos']['t1']['nombre'] == 't1.pdf', f'{label}: el archivo viaja entero')
        check('datos' not in d['adjuntos']['c1'], f'{label}: sin el ArrayBuffer crudo')
        page.wait_for_timeout(300)
        check('4 archivos' in txt(page, '#toast'), f'{label}: aviso de descarga ({txt(page, "#toast")})')
        check((get(page, 'meta')['respaldo']['ultimo'] or 0) > 1796900000000, f'{label}: cuenta como respaldo')
        bajado = dl.value.path()
        bk = pathlib.Path(SHOTS / f'respaldo-completo-{w}.json'); bk.write_bytes(pathlib.Path(bajado).read_bytes())
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

        # Restaurar en un dispositivo "nuevo" (sin datos ni archivos)
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed={}, fecha='2026-12-12T10:00:00')
        check(page.evaluate(KEYS) == [], f'{label}: dispositivo nuevo sin archivos')
        page.set_input_files('#file-import', str(bk)); page.wait_for_timeout(900)
        check(page.evaluate(KEYS) == ['c1', 'h1', 'r1', 't1'], f'{label}: restaurar devuelve los archivos')
        check(get(page, 'current')['gastos']['ga']['real'] == 12345 and len(get(page, 'history')) == 2, f'{label}: restaurar devuelve los datos')
        check('con 4 archivos' in txt(page, '#toast'), f'{label}: aviso al restaurar ({txt(page, "#toast")})')
        n = page.evaluate("adjGet('r1').then(r => r && r.datos.byteLength)")
        check(n == 40000, f'{label}: el recibo se puede abrir ({n})')
        page.click('.appbar [data-act=menu]'); page.click('[data-run=comprobantes]'); page.wait_for_selector('.sheet #arch-lista .arch-g')
        check('No está en este dispositivo' in txt(page, '.sheet [data-arch=h2]') and 'No está en este dispositivo' not in txt(page, '.sheet [data-arch=h1]'), f'{label}: el Archivo ya los tiene (solo falta el liberado)')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

    # Casos borde: respaldo viejo, entradas dañadas, liberado que vuelve
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha='2026-12-12T10:00:00')
    r = page.evaluate("restaurarAdjuntos({x:{datos64:'%%%'}, y:{nombre:'a'}, z:null})")
    check(r == {'ok': 0, 'mal': 3, 'sinLugar': False}, f'entradas dañadas no se guardan ({r})')
    check(page.evaluate("restaurarAdjuntos(undefined).then(r=>rcAvisoRestaurado(r))") == 'Respaldo restaurado', 'respaldo viejo: aviso de siempre')
    r = page.evaluate("restaurarAdjuntos({h2:{nombre:'luz-oct-2.pdf', tipo:'application/pdf', datos64:btoa('hola')}}).then(r=>[r.ok, rcAvisoRestaurado(r)])")
    check(r == [1, 'Respaldo restaurado con 1 archivo'], f'un archivo ({r})')
    check('h2' not in (get(page, 'meta').get('liberados') or {}), 'el liberado que vuelve pierde la marca')
    check(page.evaluate("rcAvisoRestaurado({ok:2, mal:1, sinLugar:false})") == 'Respaldo restaurado con 2 archivos (1 no se pudo recuperar)', 'aviso con fallidos')
    vacio = page.evaluate("JSON.parse(respaldoJSON()).adjuntos === undefined")
    check(vacio, 'el respaldo de siempre no cambia')
    # restaurar por texto un respaldo completo
    texto = pathlib.Path(SHOTS / 'respaldo-completo-390.json').read_text(encoding='utf-8')
    page.evaluate("async () => { for (const id of ['c1','h1','t1','r1']) await adjDel(id); }")
    page.click('.appbar [data-act=menu]'); page.click('[data-run=pegar]'); page.wait_for_selector('.sheet textarea')
    page.fill('.sheet textarea', texto)
    page.click('.sheet .actions button:has-text("Restaurar")'); page.wait_for_timeout(900)
    check(page.evaluate(KEYS) == ['c1', 'h1', 'h2', 'r1', 't1'], 'pegar respaldo completo devuelve los archivos')
    check('con 4 archivos' in txt(page, '#toast'), f'aviso al pegar ({txt(page, "#toast")})')
    # sin archivos en el dispositivo: la hoja lo explica
    page.evaluate("async () => { for (const id of ['c1','h1','h2','t1','r1']) await adjDel(id); }")
    page.click('.appbar [data-act=menu]'); page.click('[data-run=completo]'); page.wait_for_selector('.sheet .rc-tot')
    check(page.locator('.sheet .rc-vacio').count() == 1 and '5 archivos no van' in txt(page, '.sheet .rc-faltan'), 'sin archivos: lo explica')
    check(not errs, f'sin errores {errs}'); ctx.close()

def arrastrar(b):
    """(v4.10, ítem 33) Arrastrar y soltar fotos o PDF sobre un gasto fijo, un movimiento o la hoja abierta."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    gs = [{'id': 'ga', 'nombre': 'Luz de prueba', 'estimado': 30000, 'categoria': 'servicios', 'vence': 20, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False},
          {'id': 'gb', 'nombre': 'Seguro anual de prueba', 'estimado': 90000, 'categoria': 'otros', 'vence': 5, 'nota': '', 'frecuencia': 'anual', 'mesPago': 2, 'debito': False}]
    movs = [{'id': 'm1', 'desc': 'Supermercado de prueba', 'monto': 45000, 'categoria': 'comida', 'fecha': '2026-12-12', 'ts': 1}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': gs, 'presupuestos': {}},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {'ga': {'real': 31000, 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': movs},
            'history': [],
            'meta': {'schemaVersion': 5, 'appVersion': '4.9', 'vistoNovedades': ['4.9'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1797000000000, 'base': 0, 'pospuesto': None}}}
    # arrastra archivos inventados (name, type, bytes) sobre el selector, con los eventos del navegador
    DRAG = """([sel, files, soltar]) => { const el = document.querySelector(sel); const dt = new DataTransfer();
        for (const [n, t, size] of files) dt.items.add(new File([new Uint8Array(size).fill(37)], n, {type: t}));
        const o = {dataTransfer: dt, bubbles: true, cancelable: true};
        el.dispatchEvent(new DragEvent('dragenter', o)); const ov = new DragEvent('dragover', o); el.dispatchEvent(ov);
        const r = {prevenido: ov.defaultPrevented, efecto: dndEfecto, marca: el.closest('.drop-on') ? 'on' : el.closest('.drop-no') ? 'no' : ''};
        if (soltar) el.dispatchEvent(new DragEvent('drop', o)); return r; }"""
    for w, h, theme in [(1280, 900, 'light'), (1280, 900, 'dark'), (390, 844, 'light')]:
        label = f'arrastrar {w} {theme}'
        print(f'\n== Arrastrar y soltar (v4.10, ítem 33) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha='2026-12-13T10:00:00')
        page.evaluate("window.CM_MAS_ABIERTO = false")
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        r = page.evaluate(DRAG, ['#app [data-key=g-ga] .row-main', [['luz-dic.pdf', 'application/pdf', 5000]], False])
        check(r['prevenido'] and r['efecto'] == 'copy' and r['marca'] == 'on', f'{label}: el gasto se marca al pasar con un archivo {r}')
        page.screenshot(path=str(SHOTS / f'arrastrar-{w}-{theme}.png'))
        page.evaluate(DRAG, ['#app [data-key=g-ga] .row-main', [['luz-dic.pdf', 'application/pdf', 5000]], True]); page.wait_for_timeout(700)
        check(page.locator('.sheet #adj-bloque').count() == 1 and page.evaluate("document.querySelector('.sheet #g-mas').open"), f'{label}: se abre la hoja del gasto con los adjuntos a la vista')
        a = get(page, 'current')['gastos']['ga'].get('adj') or []
        check(len(a) == 1 and a[0]['nombre'] == 'luz-dic.pdf' and a[0]['tipo'] == 'application/pdf' and a[0]['tam'] == 5000, f'{label}: quedó adjuntado {a}')
        check(page.evaluate(f"adjGet('{a[0]['id']}').then(r => r && r.datos.byteLength)") == 5000 if a else False, f'{label}: el archivo está guardado')
        check(get(page, 'current')['gastos']['ga']['real'] == 31000 and get(page, 'meta')['schemaVersion'] == 5, f'{label}: datos intactos')
        check(page.locator('#app .drop-on').count() == 0, f'{label}: la marca se va al soltar')
        # varios sobre la hoja abierta, uno no es foto ni PDF
        page.evaluate(DRAG, ['.sheet #adj-bloque', [['foto1.png', 'image/png', 3000], ['planilla.xlsx', 'application/vnd.ms-excel', 900], ['otro.pdf', 'application/pdf', 2000]], True]); page.wait_for_timeout(1200)
        a = get(page, 'current')['gastos']['ga'].get('adj') or []
        check(len(a) == 3 and 'planilla.xlsx' not in [x['nombre'] for x in a], f'{label}: soltar varios en la hoja suma los válidos {[x["nombre"] for x in a]}')
        check('2 archivos quedaron adjuntados' in txt(page, '.sheet #adj-msg') and '1 no se pudo' in txt(page, '.sheet #adj-msg'), f'{label}: mensaje con cuántos ({txt(page, ".sheet #adj-msg")})')
        no_hscroll(page, w, label)
        page.keyboard.press('Escape'); page.wait_for_timeout(150)
        check(page.locator('#app [data-key=g-ga] .tag[title="3 comprobantes"]').count() == 1, f'{label}: la fila muestra el clip con 3')
        # gasto que no se paga este mes
        r = page.evaluate(DRAG, ['#app [data-key=g-gb] .row-main', [['seguro.pdf', 'application/pdf', 1000]], True]); page.wait_for_timeout(300)
        check(r['efecto'] == 'none' and r['marca'] == 'no' and page.locator('.sheet').count() == 0, f'{label}: un gasto de otro mes no acepta {r}')
        check('no se paga este mes' in txt(page, '#toast') and 'adj' not in (get(page, 'current')['gastos'].get('gb') or {}), f'{label}: avisa y no adjunta')
        # fuera de una fila: el navegador no abre el archivo y la app avisa
        r = page.evaluate(DRAG, ['.hero, #app', [['x.pdf', 'application/pdf', 100]], True]); page.wait_for_timeout(200)
        check(r['prevenido'] and r['efecto'] == 'none' and 'Soltá el archivo sobre un gasto' in txt(page, '#toast'), f'{label}: fuera de una fila no hace nada {r}')
        # movimiento: queda como ticket
        page.click('.nav [data-tab=movimientos]'); page.wait_for_timeout(150)
        page.evaluate(DRAG, ['#app [data-key=m-m1] .row-main', [['ticket.jpg', 'image/jpeg', 0], ['ticket.pdf', 'application/pdf', 1500]], True]); page.wait_for_timeout(900)
        m = get(page, 'current')['movimientos'][0].get('adj') or []
        check([x['nombre'] for x in m] == ['ticket.pdf'] and page.locator('.sheet .mov-det').count() == 1, f'{label}: ticket en el movimiento (el vacío no) {m}')
        check('está vacío' in txt(page, '.sheet #adj-msg') or '1 archivo quedó adjuntado' in txt(page, '.sheet #adj-msg'), f'{label}: mensaje del movimiento ({txt(page, ".sheet #adj-msg")})')
        page.keyboard.press('Escape'); page.wait_for_timeout(120)
        # un arrastre de texto (no archivos) no se toca
        pv = page.evaluate("""() => { const dt = new DataTransfer(); dt.setData('text/plain', 'hola'); const ev = new DragEvent('dragover', {dataTransfer: dt, bubbles: true, cancelable: true});
            document.querySelector('#app').dispatchEvent(ev); return ev.defaultPrevented; }""")
        check(pv is False, f'{label}: arrastrar texto no se intercepta')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def ficha(b):
    """(v4.11, ítem 35) Ficha del proveedor: número de cliente, enlace para pagar y teléfono, arriba en la hoja del gasto."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    cg = lambda page, i: next(x for x in get(page, 'config')['gastos'] if x['id'] == i)
    def g(i, n, m, **kw): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': 'servicios', 'vence': 10, 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False, **kw}
    gs = [g('ga', 'Luz de prueba', 40000, cliente='CL-0001', pagoUrl='javascript:alert(1)', tel='abc'),
          g('gb', 'Gas de prueba', 30000, pagoUrl='www.ejemplo-gas.com.ar/pagar', tel='0800 111 2222'),
          g('gc', 'Seguro de prueba', 60000, frecuencia='anual', mesPago=2, tel=12345678901234567890123456789012345)]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 500000, 'nota': ''}], 'gastos': gs, 'presupuestos': {}},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {'ga': {'real': 41000, 'pagado': False}, 'gb': {'real': '', 'pagado': True, 'fechaPago': '2026-12-10'}},
                        'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [],
            'meta': {'schemaVersion': 5, 'appVersion': '4.10', 'vistoNovedades': ['4.10'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1797000000000, 'base': 0, 'pospuesto': None}}}
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark'), (390, 844, 'dark')]:
        label = f'ficha {w} {theme}'
        print(f'\n== Ficha del proveedor (v4.11, ítem 35) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha='2026-12-14T10:00:00')
        a, bb, c = cg(page, 'ga'), cg(page, 'gb'), cg(page, 'gc')
        check(a.get('cliente') == 'CL-0001' and 'pagoUrl' not in a and 'tel' not in a, f'{label}: enlace que no es web y teléfono sin dígitos se limpian {a}')
        check(bb.get('pagoUrl') == 'https://www.ejemplo-gas.com.ar/pagar' and bb.get('tel') == '0800 111 2222', f'{label}: enlace sin https se completa {bb}')
        check('tel' not in c, f'{label}: teléfono demasiado largo se limpia {c}')
        check(get(page, 'meta')['schemaVersion'] == 5 and get(page, 'current')['gastos']['ga']['real'] == 41000, f'{label}: sin cambio de esquema ni pérdida')
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150)
        # gasto pagado con enlace y teléfono
        page.click('#app .row-main[data-act=edit-gasto][data-id=gb]'); page.wait_for_selector('.sheet [name=nombre]')
        check(page.locator('.sheet #ficha-arriba').is_visible() and page.locator('.sheet #ficha-num').count() == 0, f'{label}: ficha arriba sin cliente')
        check(page.get_attribute('.sheet #ficha-pagar', 'href') == 'https://www.ejemplo-gas.com.ar/pagar' and page.get_attribute('.sheet #ficha-pagar', 'target') == '_blank' and 'noopener' in page.get_attribute('.sheet #ficha-pagar', 'rel'), f'{label}: «Pagar en línea» abre aparte')
        check(page.get_attribute('.sheet #ficha-llamar', 'href') == 'tel:08001112222' and 'ejemplo-gas.com.ar' in txt(page, '.sheet #ficha-dom'), f'{label}: «Llamar» y dominio')
        # orden: la ficha va antes de «Más opciones»
        check(page.evaluate("(() => { const f = document.querySelector('.sheet #ficha-arriba'), m = document.querySelector('.sheet #g-mas'); return !!(f.compareDocumentPosition(m) & Node.DOCUMENT_POSITION_FOLLOWING); })()"), f'{label}: la ficha está arriba de «Más opciones»')
        page.wait_for_timeout(250); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA con la ficha {malos[:3]}')
        no_hscroll(page, w, label)
        page.screenshot(path=str(SHOTS / f'ficha-arriba-{w}-{theme}.png'))
        page.keyboard.press('Escape'); page.wait_for_timeout(150)
        # cliente: copiar
        page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #ficha-arriba')
        check(txt(page, '.sheet #ficha-num') == 'CL-0001' and page.locator('.sheet #ficha-pagar').count() == 0 and page.locator('.sheet #ficha-llamar').count() == 0, f'{label}: solo cliente')
        page.click('.sheet #ficha-copiar'); page.wait_for_timeout(250)
        m = txt(page, '.sheet #ficha-msg')
        check('copiado' in m or 'No se pudo copiar' in m, f'{label}: Copiar responde ({m!r})')
        check('Cliente CL-0001' in txt(page, '.sheet #ficha-bloque') and txt(page, '.sheet #ir-ficha') == 'Ver o editar', f'{label}: bloque en Más opciones')
        page.keyboard.press('Escape'); page.wait_for_timeout(150)
        # gasto sin ficha (no se paga este mes): cargar
        page.click('#app .row-main[data-act=edit-gasto][data-id=gc]'); page.wait_for_selector('.sheet [name=nombre]')
        check(page.locator('.sheet #ficha-arriba').count() == 0 and page.locator('.sheet #ficha-bloque').count() == 1 and txt(page, '.sheet #ir-ficha') == 'Cargar', f'{label}: sin ficha, solo «Cargar» en Más opciones')
        if not page.evaluate("document.querySelector('.sheet #g-mas').open"): page.click('.sheet #g-mas summary')
        page.click('.sheet #ir-ficha'); page.wait_for_selector('.sheet [name=pagoUrl]')
        check(txt(page, '#sheet-title') == 'Ficha de Seguro de prueba', f'{label}: título de la ficha')
        page.fill('.sheet [name=pagoUrl]', 'esto no es un enlace'); page.fill('.sheet [name=tel]', '12-34')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(150)
        check(page.get_attribute('.sheet [name=pagoUrl]', 'aria-invalid') == 'true' and page.get_attribute('.sheet [name=tel]', 'aria-invalid') == 'true' and 'tel' not in cg(page, 'gc'), f'{label}: enlace y teléfono inválidos no guardan')
        page.wait_for_timeout(200); malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA en la hoja de la ficha {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'ficha-hoja-{w}-{theme}.png'))
        page.fill('.sheet [name=cliente]', ' 99-887 '); page.fill('.sheet [name=pagoUrl]', 'https://pagos.ejemplo.com/?c=1&d=2'); page.fill('.sheet [name=tel]', '+54 11 4000-0000')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(350)
        c = cg(page, 'gc')
        check(c.get('cliente') == '99-887' and c.get('pagoUrl') == 'https://pagos.ejemplo.com/?c=1&d=2' and c.get('tel') == '+54 11 4000-0000', f'{label}: ficha guardada {c}')
        check(txt(page, '#sheet-title') == 'Editar gasto fijo' and page.locator('.sheet #ficha-arriba').is_visible() and 'Ficha del proveedor guardada' in txt(page, '#toast'), f'{label}: vuelve a la hoja del gasto con la ficha arriba')
        check(page.get_attribute('.sheet #ficha-llamar', 'href') == 'tel:+541140000000', f'{label}: tel con +')
        page.click('#toast-undo'); page.wait_for_timeout(350)
        c = cg(page, 'gc')
        check(not any(k in c for k in ('cliente', 'pagoUrl', 'tel')) and page.locator('.sheet #ficha-arriba').count() == 0, f'{label}: Deshacer deja la ficha como antes {c}')
        page.keyboard.press('Escape'); page.wait_for_timeout(150)
        # el número de cliente es el mismo de «Datos de la factura»; Volver regresa
        page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #ir-ficha')
        page.click('.sheet #ir-ficha'); page.wait_for_selector('.sheet [name=pagoUrl]')
        page.fill('.sheet [name=tel]', '0800 666 4002'); page.fill('.sheet [name=cliente]', 'CL-0002'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(350)
        page.click('.sheet #ir-fact'); page.wait_for_selector('.sheet [name=consumo]')
        check(page.input_value('.sheet [name=cliente]') == 'CL-0002', f'{label}: el cliente es el mismo en «Datos de la factura»')
        page.keyboard.press('Escape'); page.wait_for_timeout(150)
        page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #ir-ficha'); page.click('.sheet #ir-ficha'); page.wait_for_selector('.sheet [name=tel]')
        page.click('.sheet button:has-text("Volver")'); page.wait_for_timeout(200)
        check(txt(page, '#sheet-title') == 'Editar gasto fijo' and page.input_value('.sheet [name=nombre]') == 'Luz de prueba', f'{label}: Volver regresa a la hoja del gasto')
        page.fill('.sheet [name=nota]', 'nota'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        a = cg(page, 'ga')
        check(a.get('tel') == '0800 666 4002' and a.get('cliente') == 'CL-0002' and a['nota'] == 'nota', f'{label}: guardar el gasto no borra la ficha {a}')
        # vaciar todo borra
        page.click('#app .row-main[data-act=edit-gasto][data-id=ga]'); page.wait_for_selector('.sheet #ir-ficha'); page.click('.sheet #ir-ficha'); page.wait_for_selector('.sheet [name=tel]')
        page.fill('.sheet [name=tel]', ''); page.fill('.sheet [name=cliente]', ''); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        a = cg(page, 'ga')
        check('tel' not in a and 'cliente' not in a and 'borrada' in txt(page, '#toast') and page.locator('.sheet #ficha-arriba').count() == 0, f'{label}: vaciar la borra {a}')
        page.keyboard.press('Escape'); page.wait_for_timeout(150)
        # respaldo y recarga
        rj = page.evaluate("JSON.parse(respaldoJSON())")
        check(next(x for x in rj['config']['gastos'] if x['id'] == 'gb').get('tel') == '0800 111 2222', f'{label}: la ficha viaja en el respaldo')
        page.reload(); page.wait_for_selector('.hero')
        check(cg(page, 'gb').get('pagoUrl') == 'https://www.ejemplo-gas.com.ar/pagar', f'{label}: se recuerda al recargar')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def pdf_prueba(lineas, modo='plano'):
    """PDF inventado con texto en posiciones [(x, y, texto)]. modo: plano | flate | a85 | tounicode (object streams) | clave | imagen"""
    import zlib, base64
    esc = lambda s: s.encode('cp1252').replace(b'\\', b'\\\\').replace(b'(', b'\\(').replace(b')', b'\\)')
    if modo == 'tounicode':
        letras = sorted({c for _, _, s in lineas for c in s}); cod = {c: i + 1 for i, c in enumerate(letras)}
        cont = b'BT /F1 10 Tf\n' + b''.join(b'1 0 0 1 %d %d Tm <%s> Tj\n' % (x, y, ''.join('%04x' % cod[c] for c in s).encode()) for x, y, s in lineas) + b'ET'
        cmap = b'1 begincodespacerange <0000> <FFFF> endcodespacerange\n%d beginbfchar\n' % len(cod) + b''.join(b'<%04x> <%04x>\n' % (i, ord(c)) for c, i in cod.items()) + b'endbfchar'
        dentro = [(1, b'<</Type/Catalog/Pages 2 0 R>>'), (2, b'<</Type/Pages/Kids[3 0 R]/Count 1/Resources<</Font<</F1 5 0 R>>>>>>'), (3, b'<</Type/Page/Parent 2 0 R/Contents 4 0 R>>'), (5, b'<</Type/Font/Subtype/Type0/Encoding/Identity-H/ToUnicode 6 0 R>>')]
        cab, cuerpo = b'', b''
        for n, o in dentro: cab += b'%d %d ' % (n, len(cuerpo)); cuerpo += o + b' '
        st = lambda n, d, ex=b'': b'%d 0 obj<<%s/Filter/FlateDecode/Length %d>>stream\r\n' % (n, ex, len(zlib.compress(d))) + zlib.compress(d) + b'\nendstream endobj\n'
        return b'%PDF-1.5\n' + st(4, cont) + st(6, cmap) + st(7, cab + cuerpo, b'/Type/ObjStm/N %d/First %d' % (len(dentro), len(cab))) + b'%%EOF'
    cont = b'0 0 100 100 re f' if modo == 'imagen' else b'q BT /F1 10 Tf\n' + b''.join(b'1 0 0 1 %d %d Tm (%s) Tj\n' % (x, y, esc(s)) for x, y, s in lineas) + b'ET Q'
    f = b''
    if modo in ('flate', 'clave'): cont = zlib.compress(cont); f = b'/Filter/FlateDecode'
    if modo == 'a85': cont = base64.a85encode(zlib.compress(cont)) + b'~>'; f = b'/Filter[/ASCII85Decode/FlateDecode]'
    return (b'%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n3 0 obj<</Type/Page/Parent 2 0 R/Resources<</Font<</F1 5 0 R>>>>/Contents 4 0 R>>endobj\n'
            + b'4 0 obj<<%s/Length %d>>stream\n' % (f, len(cont)) + cont + b'\nendstream endobj\n5 0 obj<</Type/Font/Subtype/Type1/BaseFont/Helvetica/Encoding/WinAnsiEncoding>>endobj\n'
            + b'trailer<</Root 1 0 R%s>>\n%%%%EOF' % (b'/Encrypt 9 0 R' if modo == 'clave' else b''))

def lectura(b):
    """(v4.12, ítem 36) Monto y vencimiento leídos del PDF adjunto: siempre se elige antes de usarlos."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def g(i, n, m, **kw): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': 'servicios', 'vence': '', 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False, **kw}
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 500000, 'nota': ''}], 'gastos': [g('ga', 'Luz de prueba', 40000), g('gb', 'Gas de prueba', 30000, vence=5)], 'presupuestos': {}},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {'ga': {'real': '', 'pagado': False}, 'gb': {'real': 1000, 'pagado': False, 'fact': {'consumo': 12, 'vence1': '2026-12-05', 'vence2': '2026-12-09'}}},
                        'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': [{'id': 'm1', 'desc': 'Compra', 'monto': 500, 'categoria': 'comida', 'fecha': '2026-12-03', 'ts': 1}]},
            'history': [], 'meta': {'schemaVersion': 5, 'appVersion': '4.11', 'vistoNovedades': ['4.11'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1797000000000, 'base': 0, 'pospuesto': None}}}
    FACT = [(40, 800, 'Empresa Inventada S.A.'), (40, 760, 'Vencimiento anterior: 17/11/2026'), (300, 760, 'Subtotal $ 40.000,00'), (40, 740, 'IVA 21 % $ 8.400,00'),
            (40, 700, 'TOTAL A PAGAR'), (300, 700, 'VENCIMIENTO'), (48, 684, '$ 48.400,50'), (305, 684, '18/12/2026'), (40, 60, 'CAE 12345678901234 Vto. CAE: 28/12/2026')]
    up = lambda n, d: {'name': n, 'mimeType': 'application/pdf', 'buffer': d}
    print('\n== Leer facturas en PDF (v4.12, ítem 36): lector')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha='2026-12-15T10:00:00')
    LEE = "async l => { const r = await pdfLineas(new Uint8Array(l).buffer), o = lecturaDe(r.lineas); return {e: r.estado, m: o.monto && o.monto.n, v: o.vence && o.vence.iso, ms: o.montos.map(q => q.n), vs: o.vences.map(q => q.iso), muchos: !!o.muchos}; }"
    lee = lambda d: page.evaluate(LEE, list(d))
    for modo in ['plano', 'flate', 'a85', 'tounicode']:
        o = lee(pdf_prueba(FACT, modo)); check(o['e'] == 'ok' and o['m'] == 48400.5 and o['v'] == '2026-12-18' and '2026-12-28' not in o['vs'] and '2026-11-17' not in o['vs'], f'lector {modo}: total y vencimiento, sin CAE ni anterior {o}')
    o = lee(pdf_prueba([(40, 700, 'Saldo Actual:   $   454.000,75   U$S   20,00'), (40, 680, 'Vencimiento actual : 02-Dic-26  Pago Minimo: $ 57.050,00')], 'flate')); check(o['m'] == 454000.75 and o['v'] == '2026-12-02', f'lector: saldo en pesos y mes en letras {o}')
    o = lee(pdf_prueba([(40, 700, '1.er vencimiento 10/12/2026 Total a pagar $ 1,234.50'), (40, 680, '2.º vencimiento 20/12/2026 Total a pagar $ 1,300.00')])); check(o['m'] is None and sorted(o['ms']) == [1234.5, 1300] and o['v'] == '2026-12-10' and o['vs'] == ['2026-12-10', '2026-12-20'], f'lector: dos vencimientos, no elige el monto por vos {o}')
    o = lee(pdf_prueba([(40, 700, 'Cuota 300000.00'), (40, 660, '10/12/2026'), (400, 660, '350000.00')])); check(o['m'] is None and o['v'] is None and o['ms'][0] == 350000 and o['vs'] == ['2026-12-10'], f'lector: sin rótulos ofrece pero no elige {o}')
    o = lee(pdf_prueba([(40, 700 - 20 * i, f'TOTAL sector {i} $ {i + 1}00.000,00') for i in range(6)] + [(40, 400, 'Vto: 10/12/2026')])); check(o['muchos'] and o['ms'] == [] and o['v'] == '2026-12-10', f'lector: muchos totales, ninguno sugerido {o}')
    check(lee(pdf_prueba(FACT, 'clave'))['e'] == 'clave' and lee(pdf_prueba([], 'imagen'))['e'] == 'sintexto' and lee(b'hola')['e'] == 'error', 'lector: con clave, escaneado y archivo que no es PDF')
    d = pdf_prueba(FACT, 'flate'); check(all(isinstance(lee(d[:n])['e'], str) for n in (20, 200, 330, 420, len(d) - 60)), 'lector: PDF cortado no rompe')
    check(page.evaluate("[lecFechas('31/02/2026 1-1-26 10 de diciembre de 2026 CUIT 30-12345678-1').map(q => q.iso), lecMontos('CBU 0110123 $ 57.050 USD 20,00 -15,00 15,5 %').map(q => q.n)]") == [['2026-01-01', '2026-12-10'], [57050]], 'lector: fechas imposibles, CUIT, dólares y negativos no cuentan')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, h, theme in [(390, 844, 'light'), (1280, 900, 'dark'), (390, 844, 'dark')]:
        label = f'lectura {w} {theme}'
        print(f'\n== Leer facturas en PDF (v4.12, ítem 36) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha='2026-12-15T10:00:00')
        st = lambda i: get(page, 'current')['gastos'][i]
        cg = lambda i: next(x for x in get(page, 'config')['gastos'] if x['id'] == i)
        abrir = lambda i: (page.click(f'#app .row-main[data-act=edit-gasto][data-id={i}]'), page.wait_for_selector('.sheet #adj-bloque'))
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150); abrir('ga')
        check(page.locator('.sheet #pdf-lec').count() == 0, f'{label}: sin PDF no aparece')
        page.set_input_files('.sheet #adj-file', files=[up('luz-inventada.pdf', pdf_prueba(FACT, 'flate'))])
        page.wait_for_selector('.sheet #ir-lec:has-text("Revisar y usar")')
        check('$ 48.400,50' in txt(page, '.sheet #pdf-lec') and 'vence el 18/12' in txt(page, '.sheet #pdf-lec'), f'{label}: al adjuntar muestra lo que leyó ({txt(page, ".sheet #pdf-lec")!r})')
        check(st('ga')['real'] == '' and 'fact' not in st('ga') and len(st('ga')['adj']) == 1, f'{label}: adjuntar no carga nada solo')
        no_hscroll(page, w, label + ' hoja')
        page.locator('.sheet #pdf-lec').scroll_into_view_if_needed(); page.wait_for_timeout(100)
        page.screenshot(path=f'{SHOTS}/lectura-bloque-{w}-{theme}.png')
        page.click('.sheet #ir-lec'); page.wait_for_selector('.sheet fieldset.lec')
        check(page.locator('.sheet [name=lecMonto]:checked').get_attribute('value') == '0' and page.locator('.sheet [name=lecVence]:checked').get_attribute('value') == '0', f'{label}: «total a pagar» y vencimiento vienen elegidos')
        check(page.locator('.sheet #lec-dia').is_visible() and 'día 18' in txt(page, '.sheet #lec-dia') and page.is_checked('.sheet [name=lecDia]'), f'{label}: ofrece el día 18 como vencimiento')
        no_hscroll(page, w, label + ' elegir')
        check(page.evaluate("[...document.querySelectorAll('.sheet .lec-op')].every(e => e.getBoundingClientRect().height >= 44)"), f'{label}: opciones cómodas de tocar')
        page.wait_for_timeout(700); page.screenshot(path=f'{SHOTS}/lectura-elegir-{w}-{theme}.png')
        page.check('.sheet [name=lecMonto][value=""]'); page.check('.sheet [name=lecVence][value=""]'); page.click('.sheet .actions [type=submit]'); page.wait_for_timeout(100)
        check('Elegí un monto' in txt(page, '.sheet #lec-err') and st('ga')['real'] == '' and not page.locator('.sheet #lec-dia').is_visible(), f'{label}: sin elegir nada, avisa y no guarda')
        page.check('.sheet [name=lecMonto][value="0"]'); page.check('.sheet [name=lecVence][value="0"]')
        page.click('.sheet .actions [type=submit]'); page.wait_for_selector('.sheet [name=real]')
        check(st('ga')['real'] == 48400.5 and st('ga')['fact'] == {'vence1': '2026-12-18'} and cg('ga')['vence'] == 18 and st('ga')['pagado'] is False, f'{label}: monto y vencimiento cargados {st("ga")}')
        check(page.input_value('.sheet [name=real]') == '48.400,5' or page.input_value('.sheet [name=real]') == '48.400,50', f'{label}: la hoja muestra el monto ({page.input_value(".sheet [name=real]")})')
        page.click('.toast button'); page.wait_for_timeout(250)
        check(st('ga')['real'] == '' and 'fact' not in st('ga') and cg('ga')['vence'] == '' and len(st('ga')['adj']) == 1, f'{label}: Deshacer vuelve todo atrás {st("ga")}')
        page.click('.sheet #ir-lec'); page.wait_for_selector('.sheet fieldset.lec'); page.click('.sheet .actions [type=submit]'); page.wait_for_selector('.sheet [name=real]')
        page.keyboard.press('Escape'); page.reload(); page.wait_for_selector('.hero')
        check(st('ga')['real'] == 48400.5 and cg('ga')['vence'] == 18 and get(page, 'meta')['schemaVersion'] == 5, f'{label}: queda después de recargar, sin cambio de esquema')
        # segundo gasto: datos previos, otro mes, clave y varios PDF
        page.click('.nav [data-tab=fijos]'); page.wait_for_timeout(150); abrir('gb')
        page.set_input_files('.sheet #adj-file', files=[up('enero.pdf', pdf_prueba([(40, 700, 'Importe total $ 2.000,00'), (40, 660, 'Vto. 07/01/2027')]))]); page.wait_for_selector('.sheet #ir-lec:has-text("Revisar")')
        page.click('.sheet #ir-lec'); page.wait_for_selector('.sheet fieldset.lec')
        check(page.locator('.sheet #lec-otro').is_visible() and not page.locator('.sheet #lec-dia').is_visible() and 'Ahora: $ 1.000,00' in txt(page, '.sheet fieldset.lec'), f'{label}: avisa si la fecha es de otro mes')
        page.check('.sheet [name=lecVence][value=""]'); page.click('.sheet .actions [type=submit]'); page.wait_for_selector('.sheet [name=real]')
        check(st('gb')['real'] == 2000 and st('gb')['fact'] == {'consumo': 12, 'vence1': '2026-12-05', 'vence2': '2026-12-09'} and cg('gb')['vence'] == 5, f'{label}: solo el monto; el resto queda igual {st("gb")}')
        page.set_input_files('.sheet #adj-file', files=[up('tarjeta.pdf', pdf_prueba(FACT, 'clave'))]); page.wait_for_function("document.querySelector('.sheet #pdf-lec')?.innerText.includes('tiene clave')")
        check(page.locator('.sheet #ir-lec').count() == 0, f'{label}: con clave avisa y no ofrece leer')
        page.evaluate("sheetLectura('gb', current.gastos.gb.adj[1].id)"); page.wait_for_selector('.sheet [name=lecArch]')
        check('tiene clave' in txt(page, '.sheet #lec-nota') and page.locator('.sheet fieldset.lec').count() == 0, f'{label}: hoja de un PDF con clave')
        page.select_option('.sheet [name=lecArch]', index=0); page.wait_for_selector('.sheet fieldset.lec')
        check('$ 2.000,00' in txt(page, '.sheet fieldset.lec'), f'{label}: se puede cambiar de archivo')
        page.keyboard.press('Escape'); page.wait_for_timeout(100)
        page.evaluate("sheetMovDet('m1')"); page.wait_for_selector('.sheet #adj-file', state='attached')
        page.set_input_files('.sheet #adj-file', files=[up('ticket.pdf', pdf_prueba(FACT))]); page.wait_for_selector('.sheet [data-adj-ver]'); page.wait_for_timeout(200)
        check(page.locator('.sheet #pdf-lec').count() == 0, f'{label}: los tickets de movimientos no cambian')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def aguinaldo(b):
    """(v4.13, ítem 41) Medio aguinaldo por trabajo: esperado, cobrado, pendiente que pasa de mes. Sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    ings = [{'id': 'i1', 'nombre': 'Hospital Uno', 'estimado': 1000000, 'nota': '', 'sac': True}, {'id': 'i2', 'nombre': 'Clínica Dos', 'estimado': 600000, 'nota': '', 'sac': True},
            {'id': 'i3', 'nombre': 'Consultorio', 'estimado': 300000, 'nota': ''}]
    recs = [{'id': 'r1', 'emp': 'Uno', 'mes': '2026-10', 'neto': 1200000, 'nota': ''}, {'id': 'r2', 'emp': 'Uno', 'mes': '2026-06', 'neto': 9000000, 'nota': ''},
            {'id': 'r3', 'emp': 'Uno', 'mes': '2026-12', 'neto': 5000000, 'nota': ''}, {'id': 'r4', 'emp': 'Clínica Dos', 'mes': '2026-09', 'neto': 500000, 'nota': ''}]
    def seed(mes='Diciembre 2026', sac=None, extra=None):
        ii = ings + (extra or [])
        cur = {'mesLabel': mes, 'gastos': {'g1': {'real': '', 'pagado': False}}, 'ingresos': {i['id']: {'real': '', 'cobrado': False} for i in ii}, 'movimientos': []}
        if sac is not None: cur['sac'] = sac
        return {'config': {'ingresos': ii, 'gastos': [{'id': 'g1', 'nombre': 'Alquiler', 'estimado': 400000, 'categoria': 'hogar', 'vence': '', 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}], 'presupuestos': {}, 'recibos': recs},
                'current': cur, 'history': [], 'meta': {'schemaVersion': 5, 'appVersion': '4.12', 'vistoNovedades': ['4.12'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1797300000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-12-16T10:00:00'
    print('\n== Medio aguinaldo (v4.13): cálculo y datos viejos')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(), fecha=F)
    l = page.evaluate('sacTrabajos()')
    check([(o['id'], o['esp']) for o in l] == [('i1', 600000), ('i2', 300000)] and l[0]['base']['mes'] == '2026-10' and l[1]['base']['mes'] is None, f'mitad del mejor mes del semestre, sin junio ni el recibo de diciembre {l}')
    lim = page.evaluate("""(()=>{ const f=s=>{ const c={sac:s}; limpiarSac(c); return c.sac??null; };
        return [f('x'), f([]), f({}), f({real:5}), f({real:-1}), f({det:{a:{esp:'z',real:-3},b:{esp:10},c:{real:7,fecha:'mal',no:true},d:null}}), f({de:'Diciembre 2026'}), f({real:'',det:{a:{no:true}}})]; })()""")
    check(lim == [None, None, None, {'real': 5}, None, {'det': {'b': {'esp': 10}, 'c': {'real': 7}}}, None, {'det': {'a': {'no': True}}}], f'limpieza {lim}')
    for f, t in [('2026-12-16', 'faltan 2 días'), ('2026-12-17', 'falta 1 día'), ('2026-12-18', 'hasta <b>hoy</b>, 18 de diciembre'), ('2026-12-20', 'La fecha límite era el 18 de diciembre')]:
        ctx.clock.set_fixed_time(f + 'T10:00:00'); p = page.evaluate('sacPlazo()').replace('\xa0', ' '); check(t in p, f'plazo {f}: «{p}»')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for mes, hay in [('Junio 2026', 1), ('Julio 2026', 0), ('Noviembre 2026', 0), ('Enero 2027', 0)]:
        ctx, page, errs = new_page(b, 390, 844, seed=seed(mes), fecha=F); check(page.locator('#sac-card').count() == hay, f'{mes}: tarjeta {hay}'); ctx.close()
    viejo = seed(sac={'real': 850000}, extra=[{'id': 'sx', 'nombre': 'Medio aguinaldo', 'estimado': 0, 'sacItem': True, 'sac': False}])
    viejo['current']['ingresos']['sx'] = {'real': 850000, 'cobrado': True}
    ctx, page, errs = new_page(b, 390, 844, seed=viejo, fecha=F)
    c = txt(page, '#sac-card')
    check('$ 850.000' in c and 'Hospital Uno' not in c and get(page, 'current')['sac'] == {'real': 850000} and page.evaluate('totals().ingresos') == 2750000, f'un total anotado antes de la v4.13 se respeta «{c}»')
    page.click('#sac-card [data-act=sac-edit]'); page.fill('.sheet [name=real]', ''); page.click('.sheet .actions [type=submit]'); page.wait_for_timeout(200)
    check('Hospital Uno' in txt(page, '#sac-card') and page.locator('[data-key="i-sx"]').count() == 0 and 'sac' not in get(page, 'current'), 'vaciarlo pasa a «por trabajo»')
    page.click('.toast-undo'); page.wait_for_timeout(200)
    check(get(page, 'current')['sac'] == {'real': 850000} and page.evaluate('totals().ingresos') == 2750000, 'Deshacer devuelve el total viejo')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, h, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'dark')]:
        label = f'aguinaldo {w} {theme}'
        print(f'\n== Medio aguinaldo (v4.13) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed(), fecha=F)
        num0 = txt(page, '.hero-num'); tot0 = page.evaluate('totals().ingresos'); sac = lambda: get(page, 'current').get('sac')
        c = txt(page, '#sac-card')
        check('$ 900.000' in c and 'Mitad del neto de octubre' in c and 'Mitad de este mes' in c and 'faltan 2 días' in c and 'terminarías con $ 2.400.000' in c, f'{label}: tarjeta «{c}»')
        check(tot0 == 1900000 and '1.900.000' in num0, f'{label}: lo esperado no se suma al dinero disponible')
        page.locator('#sac-card').scroll_into_view_if_needed(); page.screenshot(path=str(SHOTS / f'sac-{w}-{theme}.png'))
        malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}'); no_hscroll(page, w, label)
        check(page.evaluate("[...document.querySelectorAll('.sac-f')].every(e=>e.getBoundingClientRect().height>=44)"), f'{label}: filas cómodas')
        page.focus('#sac-card [data-act=sac-uno][data-id=i1]'); page.keyboard.press('Enter'); page.wait_for_selector('.sheet [name=esp]')
        check('$ 600.000' in txt(page, '.sheet .frec-hint') and page.input_value('.sheet [name=fecha]') == '2026-12-16', f'{label}: la hoja explica la estimación')
        page.wait_for_timeout(400); page.screenshot(path=str(SHOTS / f'sac-hoja-{w}-{theme}.png'))
        malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en la hoja {malos[:3]}'); no_hscroll(page, w, label + ' hoja')
        page.fill('.sheet [name=real]', '-5'); page.click('.sheet .actions [type=submit]'); page.wait_for_timeout(100)
        check(page.locator('.sheet [name=real][aria-invalid=true]').count() == 1 and sac() is None, f'{label}: monto inválido no guarda')
        page.fill('.sheet [name=real]', '580.000'); page.fill('.sheet [name=esp]', '610.000'); page.click('.sheet .actions [type=submit]'); page.wait_for_timeout(250)
        check(sac() == {'real': 580000, 'det': {'i1': {'esp': 610000, 'real': 580000, 'fecha': '2026-12-16', 'nombre': 'Hospital Uno'}}}, f'{label}: guardado {sac()}')
        c = txt(page, '#sac-card')
        check('Cobraste 1 de 2' in c and 'falta $ 300.000' in c and 'esperabas $ 610.000' in c and 'Cobrado el 16/12' in c, f'{label}: parcial «{c}»')
        check(page.evaluate('totals().ingresos') == tot0 + 580000 and '2.480.000' in txt(page, '.hero-num') and 'Medio aguinaldo' in txt(page, '#ingresos-card'), f'{label}: lo cobrado sí suma')
        page.screenshot(path=str(SHOTS / f'sac-parcial-{w}-{theme}.png'))
        page.click('.toast-undo'); page.wait_for_timeout(250)
        check(sac() is None and page.evaluate('totals().ingresos') == tot0 and not any(i.get('sacItem') for i in get(page, 'config')['ingresos']), f'{label}: Deshacer vuelve todo atrás')
        page.click('#sac-card [data-act=sac-uno][data-id=i1]'); page.fill('.sheet [name=real]', '580.000'); page.click('.sheet .actions [type=submit]'); page.wait_for_timeout(200)
        page.reload(); page.wait_for_selector('#sac-card')
        check(sac()['real'] == 580000 and get(page, 'meta')['schemaVersion'] == 5, f'{label}: queda después de recargar, mismo esquema')
        k = page.evaluate("config.ingresos.find(i=>i.sacItem).id")
        page.click(f'#ingresos-card .row-main[data-id="{k}"]'); page.wait_for_selector('.sheet .sac-l'); page.click('.sheet [data-act=sac-uno][data-id=i2]'); page.wait_for_selector('.sheet [name=esp]')
        check('Clínica Dos' in txt(page, '.sheet') and page.locator('.sheet').count() == 1, f'{label}: desde Ingresos se llega a cada trabajo')
        page.click('.sheet .actions .btn:has-text("No me corresponde")'); page.wait_for_timeout(250)
        c = txt(page, '#sac-card'); check('No corresponde' in c and 'falta $' not in c and 'terminarías' not in c, f'{label}: «No me corresponde» «{c}»')
        page.click('#sac-card [data-act=sac-uno][data-id=i2]'); page.click('.sheet .actions .btn:has-text("Sí me corresponde")'); page.wait_for_timeout(250)
        page.evaluate("PRIV.on=true; render()"); check('600' not in txt(page, '#sac-card') and '300' not in txt(page, '#sac-card'), f'{label}: respeta «Ocultar montos»'); page.evaluate("PRIV.on=false; render()")
        # cierre: lo pendiente pasa a enero
        page.evaluate('sheetCerrar()'); page.wait_for_selector('#cierre-sac')
        check('Clínica Dos: pasa a Enero 2027' in txt(page, '#cierre-sac'), f'{label}: el cierre avisa')
        page.click('.sheet .actions [type=submit]'); page.wait_for_timeout(300)
        cur = get(page, 'current'); hs = get(page, 'history')[0]
        check(cur['mesLabel'] == 'Enero 2027' and cur['sac'] == {'de': 'Diciembre 2026', 'det': {'i2': {'nombre': 'Clínica Dos', 'esp': 300000}}} and hs['detalle']['sac']['cobrado'] == 580000 and hs['ingresos'] == tot0 + 580000, f'{label}: enero arranca con lo pendiente {cur.get("sac")}')
        c = txt(page, '#sac-card'); check('Pendiente de diciembre' in c and 'Hospital Uno' not in c and page.evaluate('totals().ingresos') == tot0 and 'Medio aguinaldo' not in txt(page, '#ingresos-card'), f'{label}: enero «{c}»')
        page.click('#sac-card [data-act=sac-uno][data-id=i2]'); page.fill('.sheet [name=real]', '290.000'); page.click('.sheet .actions [type=submit]'); page.wait_for_timeout(250)
        check(page.evaluate('totals().ingresos') == tot0 + 290000, f'{label}: cobrado en enero suma en enero')
        page.evaluate('sheetCerrar()'); page.wait_for_selector('.sheet [name=pasar]'); page.click('.sheet .actions [type=submit]'); page.wait_for_timeout(300)
        check('sac' not in get(page, 'current') and page.locator('#sac-card').count() == 0, f'{label}: febrero sin tarjeta')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def cobros(b):
    """(v4.14, ítem 42) Cobros sueltos: guardias extra, honorarios. Lo pendiente no suma. Sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def seed(i2=None):
        ii = [{'id': 'i1', 'nombre': 'Hospital Uno', 'estimado': 1000000, 'nota': ''}, {'id': 'i2', 'nombre': 'Guardias Dos', 'estimado': 0, 'nota': '', 'eventual': True}]
        return {'config': {'ingresos': ii, 'gastos': [{'id': 'g1', 'nombre': 'Alquiler', 'estimado': 400000, 'categoria': 'hogar', 'vence': '', 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}], 'presupuestos': {}, 'recibos': []},
                'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'g1': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}, 'i2': i2 or {'real': '', 'cobrado': False, 'fuera': True}}, 'movimientos': []},
                'history': [], 'meta': {'schemaVersion': 5, 'appVersion': '4.13', 'vistoNovedades': ['4.13'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-20T10:00:00'
    print('\n== Cobros sueltos (v4.14): limpieza y datos anteriores')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(), fecha=F)
    lim = page.evaluate("""(()=>{ const f=s=>{ limpiarCobros(s); return s; }; return [f({real:5,cobrado:true}), f({real:5,cobros:'x'}), f({real:5,cobros:[null,{monto:-1},{monto:'z'}]}),
        f({real:1,fuera:true,cobros:[{id:'a',monto:10.5,fecha:'mal',desc:3},{id:'b',monto:20,fecha:'2026-11-02',desc:'x',pend:true,fc:'2026-11-03'}]}), f({real:'',cobros:[{id:'c',monto:7,fecha:'2026-11-02',desc:'',fc:'2026-11-09'}]})]; })()""")
    check(lim == [{'real': 5, 'cobrado': True}, {'real': 5}, {'real': 5}, {'real': 10.5, 'cobrado': False, 'cobros': [{'id': 'a', 'desc': '', 'monto': 10.5, 'fecha': ''}, {'id': 'b', 'desc': 'x', 'monto': 20, 'fecha': '2026-11-02', 'pend': True}]},
                  {'real': 7, 'cobrado': True, 'cobros': [{'id': 'c', 'desc': '', 'monto': 7, 'fecha': '2026-11-02', 'fc': '2026-11-09'}]}], f'limpieza {lim}')
    check(not errs, f'sin errores {errs}'); ctx.close()
    ctx, page, errs = new_page(b, 390, 844, seed=seed({'real': 80000, 'cobrado': True}), fecha=F)
    check(page.evaluate('totals().ingresos') == 1080000 and 'Eventual' in txt(page, '[data-key=i-i2]'), 'un eventual con monto anotado antes sigue igual')
    page.click('#app .row-main[data-id=i2]'); page.click('.sheet #ir-cob'); page.wait_for_selector('.sheet [name=monto]')
    check('$ 80.000 que ya tenías' in txt(page, '#cob-hint'), 'avisa que lo ya anotado se conserva')
    page.fill('.sheet [name=monto]', '20.000'); page.click('.sheet [type=submit]'); page.wait_for_timeout(250)
    check(page.evaluate('totals().ingresos') == 1100000 and len(get(page, 'current')['ingresos']['i2']['cobros']) == 2, 'lo ya anotado queda como primer cobro y suma')
    page.click('#toast-undo'); page.wait_for_timeout(250)
    check(get(page, 'current')['ingresos']['i2'] == {'real': 80000, 'cobrado': True} and page.locator('.sheet').count() == 0, 'Deshacer deja todo como estaba')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, h, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light')]:
        label = f'cobros {w} {theme}'
        print(f'\n== Cobros sueltos (v4.14) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed(), fecha=F)
        i2 = lambda: get(page, 'current')['ingresos']['i2']; tot = lambda: page.evaluate('[totals().ingresos, totals().cobrado]')
        page.click('#app [data-act=ing-sumar][data-id=i2]'); page.wait_for_selector('.sheet [name=monto]')
        check('Guardias Dos' in txt(page, '#sheet-title') and page.locator('.sheet [name=fuente]').count() == 0, f'{label}: «Sumar» sin monto habitual abre el cobro')
        page.click('.sheet [type=submit]'); check('Ingresá el monto' in txt(page, '.sheet') and 'cobros' not in i2(), f'{label}: sin monto no guarda')
        page.fill('.sheet [name=monto]', '150.000'); page.fill('.sheet [name=desc]', 'Guardia del sábado'); page.fill('.sheet [name=fecha]', '2026-11-14'); page.click('.sheet [type=submit]'); page.wait_for_timeout(250)
        check(tot() == [1150000, 150000] and i2()['cobrado'] is True and 'fuera' not in i2(), f'{label}: suma {tot()}')
        page.click('.sheet button:has-text("Anotar otro")'); page.wait_for_selector('.sheet [name=monto]')
        page.fill('.sheet [name=monto]', '90.000'); page.fill('.sheet [name=desc]', 'Guardia del domingo'); page.fill('.sheet [name=fecha]', '2026-11-15'); page.check('.sheet [name=estado][value=pend]'); page.wait_for_timeout(300)
        malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en el alta {malos[:3]}'); page.screenshot(path=str(SHOTS / f'v414-alta-{w}-{theme}.png'))
        page.click('.sheet [type=submit]'); page.wait_for_timeout(400)
        c = txt(page, '.sheet'); check('Falta cobrar' in c and '$ 90.000' in c and '$ 150.000' in c and 'Guardia del domingo' in c, f'{label}: lista')
        check(tot() == [1150000, 150000] and i2()['cobrado'] is False, f'{label}: lo pendiente no suma {tot()}')
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en la lista {malos[:3]}'); page.screenshot(path=str(SHOTS / f'v414-lista-{w}-{theme}.png'))
        page.keyboard.press('Escape'); page.wait_for_timeout(6300)
        r = txt(page, '[data-key=i-i2]'); check('Falta cobrar $ 90.000' in r and '2 cobros' in r and '$ 150.000' in r, f'{label}: fila «{r}»')
        check('$ 90.000' in txt(page, '#cob-nota'), f'{label}: nota al pie'); no_hscroll(page, w, label)
        check(page.evaluate("(()=>{ const [a,b]=document.querySelectorAll('.card-pie.dos button'); return a.offsetTop===b.offsetTop; })()"), f'{label}: los dos botones en un renglón')
        malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en el Resumen {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v414-resumen-{w}-{theme}.png'), full_page=True)
        page.evaluate('PRIV.on=true; render()'); check('90.000' not in txt(page, '#ingresos-card') and '150.000' not in txt(page, '#ingresos-card'), f'{label}: respeta «Ocultar montos»'); page.evaluate('PRIV.on=false; render()')
        # tildar = cobré todo, con Deshacer; «Ya lo cobré» desde la lista
        page.click('[data-key=i-i2] .check'); page.wait_for_timeout(250); check(tot() == [1240000, 240000] and i2()['cobrado'] is True, f'{label}: tildar cobra lo pendiente')
        page.click('#toast-undo'); page.wait_for_timeout(250); check(tot() == [1150000, 150000] and i2()['cobros'][1].get('pend') is True, f'{label}: Deshacer')
        page.click('#app .row-main[data-id=i2]'); page.click('.sheet [data-cob-ok]'); page.wait_for_timeout(300)
        check('Cobrado el 20/11' in txt(page, '.sheet') and tot()[0] == 1240000 and page.locator('[data-cob-ok]').count() == 0, f'{label}: «Ya lo cobré» con la fecha')
        # cambiar y quitar
        page.click('.sheet .cob-f:has-text("domingo") [data-cob]'); page.wait_for_selector('.sheet [name=monto]'); page.fill('.sheet [name=monto]', '95.000'); page.check('.sheet [name=estado][value=pend]'); page.click('.sheet [type=submit]'); page.wait_for_timeout(250)
        check(i2()['cobros'][1]['monto'] == 95000 and i2()['cobros'][1].get('pend') is True and 'fc' not in i2()['cobros'][1], f'{label}: cambiar')
        page.click('.sheet .cob-f:has-text("sábado") [data-cob]'); page.click('.sheet button:has-text("Quitar")'); page.wait_for_timeout(250); check(len(i2()['cobros']) == 1 and tot()[0] == 1000000, f'{label}: quitar')
        page.click('#toast-undo'); page.wait_for_timeout(250); check(len(i2()['cobros']) == 2 and 'sábado' in txt(page, '.sheet'), f'{label}: Deshacer el quitar, con la lista abierta')
        # datos del ingreso: no pisa los cobros
        page.click('.sheet #cob-edit'); page.wait_for_selector('.sheet [name=nombre]')
        check(page.locator('.sheet [name=real]').count() == 0 and page.locator('.sheet [name=tipo]').count() == 0 and page.locator('.sheet button:has-text("Este mes no")').count() == 0, f'{label}: con cobros no se pisa el total a mano')
        page.fill('.sheet [name=nombre]', 'Guardias extra Dos'); page.click('.sheet [type=submit]'); page.wait_for_timeout(250)
        check(tot()[0] == 1150000 and len(i2()['cobros']) == 2 and get(page, 'config')['ingresos'][1]['eventual'] is True, f'{label}: cambiar el nombre conserva los cobros')
        # desde el botón: ingreso nuevo, nombre de un fijo, Deshacer
        page.click('#app [data-act=cobro]'); page.wait_for_selector('.sheet [name=fuente]'); check(not page.is_visible('.sheet [name=nuevo]'), f'{label}: «nombre» solo para otro lugar')
        page.select_option('.sheet [name=fuente]', 'nuevo'); page.fill('.sheet [name=monto]', '30.000'); page.click('.sheet [type=submit]'); check('Escribí de dónde viene' in txt(page, '.sheet'), f'{label}: pide el nombre')
        page.fill('.sheet [name=nuevo]', 'hospital uno'); page.click('.sheet [type=submit]'); check('ya es un ingreso fijo' in txt(page, '.sheet'), f'{label}: no mezcla con un fijo')
        page.fill('.sheet [name=nuevo]', 'Charlas'); page.click('.sheet [type=submit]'); page.wait_for_timeout(250)
        check([i['nombre'] for i in get(page, 'config')['ingresos']] == ['Hospital Uno', 'Guardias extra Dos', 'Charlas'] and tot()[0] == 1180000, f'{label}: ingreso nuevo')
        page.click('#toast-undo'); page.wait_for_timeout(250); check(len(get(page, 'config')['ingresos']) == 2 and len(get(page, 'current')['ingresos']) == 2 and tot()[0] == 1150000 and page.locator('.sheet').count() == 0, f'{label}: Deshacer lo saca')
        page.click('.fab' if page.is_visible('.fab') else '#app [data-act=cobro]'); page.wait_for_selector('.sheet')
        if page.locator('.sheet button:has-text("Cobro suelto")').count(): page.wait_for_timeout(350); page.screenshot(path=str(SHOTS / f'v414-fab-{w}-{theme}.png')); page.click('.sheet button:has-text("Cobro suelto")')
        page.wait_for_selector('.sheet [name=fuente]'); page.keyboard.press('Escape')
        # recarga, CSV, informe
        page.reload(); page.wait_for_selector('.hero'); check(tot()[0] == 1150000 and len(i2()['cobros']) == 2, f'{label}: recarga')
        csv = page.evaluate("(()=>{ let r=''; const d=download; download=(n,t)=>{ r=t; }; MENU.csv(); download=d; return r; })()")
        check('"Guardias extra Dos · Guardia del sábado";"";"2026-11-14";"";"150000";"Cobrado"' in csv and '"95000";"Pendiente"' in csv, f'{label}: CSV')
        check('Guardia del domingo' in page.evaluate('informeHTML()') and 'Falta cobrar' in page.evaluate('informeHTML()'), f'{label}: informe')
        # cierre
        page.evaluate('sheetCerrar()'); page.wait_for_selector('#cierre-cob'); check('$ 95.000 de Guardias extra Dos: pasa a Diciembre 2026' in txt(page, '#cierre-cob'), f'{label}: el cierre avisa')
        page.click('.sheet .actions [type=submit]'); page.wait_for_timeout(300); hs = get(page, 'history')[0]
        check(hs['ingresos'] == 1150000 and [q['monto'] for q in hs['detalle']['cobros']['i2']['l']] == [150000], f'{label}: historial con lo cobrado')
        check(tot()[0] == 1000000 and [(q['monto'], q.get('pend')) for q in i2()['cobros']] == [(95000, True)] and 'Falta cobrar $ 95.000' in txt(page, '[data-key=i-i2]'), f'{label}: diciembre arranca con lo pendiente, sin sumarlo')
        page.click('.nav [data-tab=historial]'); page.click('.h-head'); page.wait_for_timeout(150); check('Guardia del sábado $ 150.000 (14/11)' in txt(page, '.h-detail'), f'{label}: detalle en el Historial'); no_hscroll(page, w, f'{label} historial')
        page.click('.nav [data-tab=resumen]'); page.click('#app .row-main[data-id=i2]'); page.click('.sheet [data-cob]'); page.click('.sheet button:has-text("Quitar")'); page.wait_for_timeout(250)
        check(i2() == {'real': '', 'cobrado': False, 'fuera': True} and page.locator('[data-key=ip-i2]').count() == 1, f'{label}: sin cobros vuelve a «Posibles»')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def diacobro(b):
    """(v4.15, ítem 43) Día de cobro esperado y aviso si pasó y no figura como cobrado. Sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def seed(dias=True):
        ii = [{'id': 'i1', 'nombre': 'Hospital Uno', 'estimado': 1000000, 'nota': ''}, {'id': 'i3', 'nombre': 'Sanatorio Tres', 'estimado': 500000, 'nota': ''},
              {'id': 'i2', 'nombre': 'Guardias Dos', 'estimado': 0, 'nota': '', 'eventual': True}]
        if dias: ii[0]['diaCobro'] = 5; ii[1]['diaCobro'] = 25
        return {'config': {'ingresos': ii, 'gastos': [{'id': 'g1', 'nombre': 'Alquiler', 'estimado': 400000, 'categoria': 'hogar', 'vence': '', 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}], 'presupuestos': {}, 'recibos': []},
                'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'g1': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}, 'i3': {'real': '', 'cobrado': False}, 'i2': {'real': '', 'cobrado': False, 'fuera': True}}, 'movimientos': []},
                'history': [], 'meta': {'schemaVersion': 5, 'appVersion': '4.14', 'vistoNovedades': ['4.14'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-20T10:00:00'
    print('\n== Día de cobro (v4.15): limpieza, cálculo y datos anteriores')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(False), fecha=F)
    check(page.locator('#aviso-cobro').count() == 0 and 'Pendiente' in txt(page, '[data-key=i-i1]'), 'sin día de cobro: todo como antes')
    check(all('diaCobro' not in i for i in get(page, 'config')['ingresos']) and get(page, 'meta')['schemaVersion'] == 5, 'datos y esquema intactos')
    lim = page.evaluate("""(()=>{ const f=o=>{ limpiarDiaCobro(o); return o.diaCobro===undefined?null:o.diaCobro; };
        return [f({diaCobro:5}), f({diaCobro:'12'}), f({diaCobro:0}), f({diaCobro:32}), f({diaCobro:4.5}), f({diaCobro:'x'}), f({diaCobro:null}), f({diaCobro:7, eventual:true}), f({})]; })()""")
    check(lim == [5, 12, None, None, None, None, None, None, None], f'limpieza {lim}')
    calc = page.evaluate("""(()=>{ const n=new Date(2026,10,20); return [cobroEsperado({diaCobro:5},n), cobroEsperado({diaCobro:31},n), cobroEsperado({diaCobro:20},n), cobroEsperado({diaCobro:5,eventual:true},n), cobroEsperado({},n)]; })()""")
    check(calc[0] == {'dia': 5, 'iso': '2026-11-05', 'diff': -15} and calc[1] == {'dia': 30, 'iso': '2026-11-30', 'diff': 10} and calc[2]['diff'] == 0 and calc[3] is None and calc[4] is None, f'cálculo {calc}')
    check(page.evaluate("(()=>{ current.mesLabel='Febrero 2027'; const r=cobroEsperado({diaCobro:31}, new Date(2026,10,20)); current.mesLabel='Noviembre 2026'; return r.iso; })()") == '2027-02-28', '31 en febrero toma el último día')
    check(page.evaluate("(()=>{ current.mesLabel='Octubre 2026'; const r=cobroEsperado({diaCobro:25}, new Date(2026,10,20)); current.mesLabel='Noviembre 2026'; return r.diff; })()") == -26, 'mes sin cerrar: el día ya pasó')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, h, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light')]:
        label = f'diacobro {w} {theme}'
        print(f'\n== Día de cobro (v4.15) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed(), fecha=F)
        ing = lambda k: get(page, 'current')['ingresos'][k]
        check(page.locator('#aviso-cobro').count() == 1, f'{label}: aparece el aviso')
        a = txt(page, '#aviso-cobro'); check('Hospital Uno: todavía no figura como cobrado' in a and 'Esperado el 5/11 · hace 15 días' in a and '$ 1.000.000' in a and 'Sanatorio' not in a, f'{label}: texto «{a[:160]}»')
        check('Esperado el 5/11' in txt(page, '[data-key=i-i1]') and 'Se cobra el 25/11' in txt(page, '[data-key=i-i3]'), f'{label}: etiquetas en las filas')
        no_hscroll(page, w, label); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v415-aviso-{w}-{theme}.png'), full_page=False)
        page.evaluate('PRIV.on=true; render()'); check('1.000.000' not in txt(page, '#aviso-cobro'), f'{label}: respeta «Ocultar montos»'); page.evaluate('PRIV.on=false; render()')
        page.click('#aviso-cobro [data-act=aviso-cobrar][data-id=i1]'); page.wait_for_timeout(250)
        check(ing('i1')['cobrado'] is True and page.locator('#aviso-cobro').count() == 0, f'{label}: «Cobrado» lo marca y el aviso se va')
        page.click('#toast-undo'); page.wait_for_timeout(250); check(ing('i1')['cobrado'] is False and page.locator('#aviso-cobro').count() == 1, f'{label}: Deshacer')
        # con el monto real escrito, avisa ese monto
        page.click('#app .row-main[data-id=i1]'); page.wait_for_selector('.sheet [name=diaCobro]')
        check(page.input_value('.sheet [name=diaCobro]') == '5' and 'Si pasa el 5' in txt(page, '#dc-hint'), f'{label}: la hoja muestra el día')
        page.fill('.sheet [name=real]', '950.000'); page.fill('.sheet [name=diaCobro]', '40'); page.click('.sheet [type=submit]')
        check('del 1 al 31' in txt(page, '.sheet') and get(page, 'config')['ingresos'][0]['diaCobro'] == 5, f'{label}: día inválido no guarda')
        page.fill('.sheet [name=diaCobro]', '31'); page.wait_for_timeout(100); check('último día' in txt(page, '#dc-hint'), f'{label}: pista de meses cortos')
        malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en la hoja {malos[:3]}'); page.screenshot(path=str(SHOTS / f'v415-hoja-{w}-{theme}.png'))
        page.fill('.sheet [name=diaCobro]', '3'); page.click('.sheet [type=submit]'); page.wait_for_timeout(300)
        check(get(page, 'config')['ingresos'][0]['diaCobro'] == 3 and '$ 950.000' in txt(page, '#aviso-cobro') and 'Esperado el 3/11 · hace 17 días' in txt(page, '#aviso-cobro'), f'{label}: guarda y avisa el monto real')
        # el otro también atrasado: dos en la lista
        page.click('#app .row-main[data-id=i3]'); page.wait_for_selector('.sheet [name=diaCobro]'); page.fill('.sheet [name=diaCobro]', '19'); page.click('.sheet [type=submit]'); page.wait_for_timeout(300)
        a = txt(page, '#aviso-cobro'); check('2 cobros que esperabas' in a and 'ayer' in a and '$ 1.450.000' in a, f'{label}: dos atrasados «{a[:120]}»')
        # pasar a eventual borra el día; vaciar el día lo saca
        page.click('#app .row-main[data-id=i3]'); page.wait_for_selector('.sheet [name=diaCobro]'); page.check('.sheet [name=tipo][value=eventual]'); page.wait_for_timeout(100)
        check(not page.is_visible('.sheet [name=diaCobro]'), f'{label}: en eventual no se pide el día')
        page.click('.sheet [type=submit]'); page.wait_for_timeout(300); check('diaCobro' not in get(page, 'config')['ingresos'][1], f'{label}: eventual sin día')
        page.click('#app .row-main[data-id=i1]'); page.wait_for_selector('.sheet [name=diaCobro]'); page.fill('.sheet [name=diaCobro]', ''); page.click('.sheet [type=submit]'); page.wait_for_timeout(300)
        check('diaCobro' not in get(page, 'config')['ingresos'][0] and page.locator('#aviso-cobro').count() == 0, f'{label}: vaciar el día saca el aviso')
        # nuevo ingreso con día
        page.evaluate('sheetIngreso(null)'); page.wait_for_selector('.sheet [name=nombre]'); page.fill('.sheet [name=nombre]', 'Consultorio'); page.fill('.sheet [name=estimado]', '200.000'); page.fill('.sheet [name=diaCobro]', '10'); page.click('.sheet [type=submit]'); page.wait_for_timeout(300)
        nx = get(page, 'config')['ingresos'][-1]; check(nx['nombre'] == 'Consultorio' and nx['diaCobro'] == 10 and 'Consultorio: todavía no' in txt(page, '#aviso-cobro'), f'{label}: ingreso nuevo con día')
        # Más tarde: hasta mañana, sobrevive a la recarga
        page.click('#aviso-cobro [data-act=cobro-luego]'); page.wait_for_timeout(250)
        check(page.locator('#aviso-cobro').count() == 0 and get(page, 'meta')['cobroAviso'] == {'pospuesto': '2026-11-20'}, f'{label}: «Más tarde»')
        page.reload(); page.wait_for_selector('.hero'); check(page.locator('#aviso-cobro').count() == 0 and get(page, 'config')['ingresos'][-1]['diaCobro'] == 10, f'{label}: recarga')
        check(get(page, 'meta')['schemaVersion'] == 5, f'{label}: sin cambio de esquema')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    ctx, page, errs = new_page(b, 390, 844, seed=seed(), fecha='2026-11-21T09:00:00')
    check(page.locator('#aviso-cobro').count() == 1, 'al día siguiente vuelve (sin «Más tarde» de hoy)')
    page.click('.nav [data-tab=resumen]') if page.locator('.nav [data-tab=resumen]').count() else None
    page.click('#aviso-cobro [data-act=ver-ingresos]'); page.wait_for_timeout(600)
    check(page.evaluate("Math.abs(document.getElementById('ingresos-card').getBoundingClientRect().top) < 120"), '«Ver ingresos» lleva a la tarjeta')
    check(not errs, f'sin errores {errs}'); ctx.close()

def recibo_pct(b):
    """(v4.16, ítem 44) Porcentaje de descuentos (bruto vs neto) por recibo: solo lee config.recibos, sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    recs = [{'id': 'p1', 'emp': 'Hospital Prueba', 'mes': '2026-09', 'neto': 820000, 'nota': '', 'det': {'bruto': 1000000, 'jub': 110000, 'os': 30000, 'pami': 30000, 'sind': 10000}},
            {'id': 'p2', 'emp': 'Hospital Prueba', 'mes': '2026-10', 'neto': 800000, 'nota': '', 'det': {'bruto': 1000000, 'jub': 110000, 'os': 30000, 'pami': 30000, 'gan': 30000}},
            {'id': 'p3', 'emp': 'Clínica Ejemplo', 'mes': '2026-10', 'neto': 425000, 'nota': '', 'det': {'bruto': 500000}},
            {'id': 'p4', 'emp': 'Clínica Ejemplo', 'mes': '2026-11', 'neto': 430000, 'nota': ''},
            {'id': 'p5', 'emp': 'Sin Bruto', 'mes': '2026-11', 'neto': 100000, 'nota': ''}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo de prueba', 'estimado': 500000, 'nota': ''}], 'gastos': [], 'presupuestos': {}, 'recibos': recs},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [],
            'meta': {'schemaVersion': 5, 'appVersion': '4.15', 'vistoNovedades': ['4.15'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1797000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-12-19T10:00:00'
    print('\n== Porcentaje de descuentos (v4.16): cálculo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    r = page.evaluate("""(()=>{ const R=id=>config.recibos.find(r=>r.id===id);
        return {p1:recDescInfo(R('p1')), p3:recDescInfo(R('p3')), p4:recDescInfo(R('p4')), p5:recDescInfo(R('p5')),
          mayor:recDescInfo({neto:900, det:{bruto:800}}), cero:recDescInfo({neto:0, det:{bruto:0, jub:10}}), raro:recDescInfo({neto:'x', det:{bruto:100}}),
          fila1:recDescFila(R('p1')), fila3:recDescFila(R('p3')), fila5:recDescFila(R('p5')), txt:recPctTxt(18.46)}; })()""")
    check(r['p1']['base'] == 'det' and r['p1']['desc'] == 180000 and abs(r['p1']['pct'] - 18) < 1e-9, f'con detalle: 180.000 de 1.000.000 = 18 % {r["p1"]}')
    check(r['p3']['base'] == 'neto' and r['p3']['desc'] == 75000 and abs(r['p3']['pct'] - 15) < 1e-9, f'sin descuentos cargados usa bruto − neto {r["p3"]}')
    check(r['p4'] is None and r['p5'] is None and r['mayor'] is None and r['cero'] is None and r['raro'] is None, 'sin bruto, bruto 0, neto mayor al bruto o neto inválido: sin porcentaje')
    check(r['fila1'].replace('\xa0', ' ') == ' · Desc. $ 180.000 · 18 %' and r['fila3'] == ' · Se va el 15 % (bruto vs neto)' and r['fila5'] == '', f'textos de la fila {r["fila1"]!r} {r["fila3"]!r}')
    check(r['txt'] == '18,5 %', f'redondeo a un decimal con coma {r["txt"]}')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, h, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light')]:
        label = f'descuentos {w} {theme}'
        print(f'\n== Porcentaje de descuentos (v4.16) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed, fecha=F)
        antes = get(page, 'config')['recibos']
        page.click('#ingresos-card [data-act=recibos]'); page.wait_for_selector('.sheet .rec-f')
        filas = txt(page, '.sheet')
        check('Desc. $ 180.000 · 18 %' in filas and 'Desc. $ 200.000 · 20 %' in filas and 'Se va el 15 % (bruto vs neto)' in filas, f'{label}: porcentaje en cada fila')
        check(page.locator('.sheet [data-rec-desc]').count() == 2, f'{label}: línea de descuentos solo en los empleadores con bruto')
        hp = txt(page, '.sheet section.arch-g:has-text("Hospital Prueba") [data-rec-desc]')
        check('Descuentos: 20 % del bruto en Oct 2026' in hp and '▲ 2 puntos vs Sep 2026' in hp and 'Promedio 19 % en 2 meses' in hp, f'{label}: último mes, variación y promedio «{hp}»')
        check(page.locator('.sheet section.arch-g:has-text("Hospital Prueba") [data-rec-desc] .down').count() == 1, f'{label}: la suba va en rojo')
        ce = txt(page, '.sheet section.arch-g:has-text("Clínica Ejemplo") [data-rec-desc]')
        check('15 % del bruto en Oct 2026 (bruto menos neto)' in ce and 'Promedio' not in ce, f'{label}: con un solo mes y base neto «{ce}»')
        page.wait_for_timeout(400)
        page.screenshot(path=str(SHOTS / f'desc-{w}-{theme}.png'))
        malos = page.evaluate(AUDIT_JS)
        check(not malos, f'{label}: contraste AA {malos[:3]}')
        no_hscroll(page, w, label)
        page.click('[data-rec-abrir=p2]'); page.wait_for_selector('.sheet #rec-det')
        sm = txt(page, '.sheet #rec-det summary')
        check('descuentos $ 200.000 (20 %)' in sm, f'{label}: el resumen del detalle dice el % «{sm}»')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        check(get(page, 'config')['recibos'] == antes and get(page, 'meta')['schemaVersion'] == 5, f'{label}: no cambia los datos ni el esquema')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()
    print('\n== Porcentaje de descuentos (v4.16): bajada, igual y ocultar montos')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    r = page.evaluate("""(()=>{ const a=recDescResumen([{id:'x1',emp:'X',mes:'2026-01',neto:'',det:{bruto:1000,jub:200}},{id:'x2',emp:'X',mes:'2026-02',neto:'',det:{bruto:1000,jub:150}}]);
        const b=recDescResumen([{id:'y1',emp:'Y',mes:'2026-01',neto:800,det:{bruto:1000}},{id:'y2',emp:'Y',mes:'2026-02',neto:800,det:{bruto:1000}}]);
        const c=recDescResumen([{id:'z1',emp:'Z',mes:'2026-03',neto:500,det:{bruto:1000,jub:100}},{id:'z2',emp:'Z',mes:'2026-03',neto:400,det:{bruto:1000,jub:300}}]);
        PRIV.on=true; const d=recDescFila(config.recibos.find(r=>r.id==='p1')); PRIV.on=false; return {a,b,c,d}; })()""")
    check('▼ 5 puntos' in r['a'] and 'class="up"' in r['a'], 'si bajan los descuentos, ▼ en verde')
    check('igual que Ene 2026' in r['b'] and '1 punto' not in r['b'], 'mismo porcentaje: «igual que»')
    check('<b>20 %</b> del bruto en Mar 2026' in r['c'], f'dos recibos del mismo mes se suman: 400 de 2000 = 20 % {r["c"]}')
    check('•••' in r['d'] and '18 %' in r['d'] and '180' not in r['d'], f'con «Ocultar montos» se ve el % pero no el monto {r["d"]!r}')
    check(not errs, f'sin errores {errs}'); ctx.close()

def consultorio(b):
    """(v4.17, ítem 45) Cobros del consultorio: particulares y obras sociales, con pendientes. Sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def seed(cons=True, cobros=None, hist=True):
        ii = [{'id': 'i1', 'nombre': 'Hospital Uno', 'estimado': 1000000, 'nota': ''}, {'id': 'i2', 'nombre': 'Guardias Dos', 'estimado': 0, 'nota': '', 'eventual': True}]
        if cons: ii.append({'id': 'i3', 'nombre': 'Consultorio Prueba', 'estimado': 0, 'nota': '', 'eventual': True})
        l = cobros if cobros is not None else [
            {'id': 'c1', 'desc': 'Consulta Pérez', 'monto': 30000, 'fecha': '2026-11-05', 'quien': 'part'},
            {'id': 'c2', 'desc': 'Prestaciones septiembre', 'monto': 120000, 'fecha': '2026-10-10', 'pend': True, 'quien': 'os', 'os': 'OSDE'},
            {'id': 'c3', 'desc': 'Prestaciones octubre', 'monto': 80000, 'fecha': '2026-11-12', 'pend': True, 'quien': 'os', 'os': 'Swiss Medical'},
            {'id': 'c4', 'desc': 'Liquidación agosto', 'monto': 50000, 'fecha': '2026-11-15', 'quien': 'os', 'os': 'osde'},
            {'id': 'c5', 'desc': 'Charla', 'monto': 10000, 'fecha': '2026-11-02'}]
        ci = {'i1': {'real': '', 'cobrado': False}, 'i2': {'real': '', 'cobrado': False, 'fuera': True}}
        if cons: ci['i3'] = {'real': 90000, 'cobrado': False, 'cobros': l} if l else {'real': '', 'cobrado': False, 'fuera': True}
        hh = [{'mesLabel': 'Octubre 2026', 'ingresos': 1200000, 'gastos': 400000, 'ahorro': 800000, 'guardado': '2026-11-01T10:00:00.000Z',
               'detalle': {'porCat': {}, 'reales': {}, 'cobros': {'i3': {'nombre': 'Consultorio Prueba', 'l': [{'id': 'h1', 'desc': '', 'monto': 40000, 'fecha': '2026-10-03', 'quien': 'part'}, {'id': 'h2', 'desc': '', 'monto': 60000, 'fecha': '2026-10-20', 'quien': 'os', 'os': 'OSDE'}, {'id': 'h3', 'desc': 'sin quien', 'monto': 5000, 'fecha': '2026-10-21'}]}}}},
              {'mesLabel': 'Septiembre 2026', 'ingresos': 1000000, 'gastos': 400000, 'ahorro': 600000, 'guardado': '2026-10-01T10:00:00.000Z', 'detalle': {'porCat': {}, 'reales': {}}}] if hist else []
        return {'config': {'ingresos': ii, 'gastos': [{'id': 'g1', 'nombre': 'Alquiler', 'estimado': 400000, 'categoria': 'hogar', 'vence': '', 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}], 'presupuestos': {}, 'recibos': []},
                'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'g1': {'real': '', 'pagado': False}}, 'ingresos': ci, 'movimientos': []},
                'history': hh, 'meta': {'schemaVersion': 5, 'appVersion': '4.16', 'vistoNovedades': ['4.16'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-20T10:00:00'
    print('\n== Cobros del consultorio (v4.17): limpieza, datos anteriores y cálculo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(), fecha=F)
    lim = page.evaluate("""(()=>{ const f=c=>{ const s={real:'',cobros:[{id:'a',monto:5,fecha:'2026-11-01',...c}]}; limpiarCobros(s); return s.cobros[0]; };
        return [f({quien:'part',os:'X'}), f({quien:'os',os:'  OSDE  '}), f({quien:'os',os:''}), f({quien:'os',os:7}), f({quien:'otro'}), f({quien:'os',os:'x'.repeat(60)}).os.length, f({})]; })()""")
    check(lim[0] == {'id': 'a', 'desc': '', 'monto': 5, 'fecha': '2026-11-01', 'quien': 'part'} and lim[1].get('os') == 'OSDE' and lim[2] == lim[3] == {'id': 'a', 'desc': '', 'monto': 5, 'fecha': '2026-11-01', 'quien': 'os'}
          and 'quien' not in lim[4] and lim[5] == 40 and lim[6] == {'id': 'a', 'desc': '', 'monto': 5, 'fecha': '2026-11-01'}, f'limpieza {lim}')
    d = page.evaluate('consData()')
    check(d['tot'] == {'part': 30000, 'os': 50000, 'pend': 200000}, f"totales {d['tot']}")
    check([g['nombre'] for g in d['grupos']] == ['Particular', 'OSDE', 'Swiss Medical'] and d['grupos'][1]['n'] == 2, f"grupos: OSDE y osde son la misma {[(g['nombre'], g['n']) for g in d['grupos']]}")
    check(d['ant'] == [{'mes': 'Octubre 2026', 'part': 40000, 'os': 60000}], f"meses anteriores {d['ant']}")
    check(page.evaluate('osNombres()') == ['OSDE', 'Swiss Medical'], 'nombres de obras sociales sin repetir')
    check(page.evaluate('totals().ingresos') == 1090000, f"lo pendiente no suma {page.evaluate('totals().ingresos')}")
    cc = page.evaluate('cobParaCerrar()')
    check([c.get('os') for c in cc['pend'][0]['l']] == ['OSDE', 'Swiss Medical'] and cc['hist']['i3']['l'][0]['quien'] == 'part', 'al cerrar, lo pendiente pasa con su obra social')
    check(not errs, f'sin errores {errs}'); ctx.close()
    ctx, page, errs = new_page(b, 390, 844, seed=seed(cons=False, hist=False), fecha=F)
    antes = get(page, 'current')
    page.click('#app [data-act=consultorio]'); page.wait_for_selector('.sheet .cons-vacio')
    check('$ 0' in txt(page, '#cons-tot') and page.locator('.sheet .cons-h').count() == 0, 'datos de antes (sin obras sociales): estado vacío')
    page.click('.sheet button:has-text("Anotar cobro")'); page.wait_for_selector('.sheet [name=monto]')
    check(page.input_value('.sheet [name=fuente]') == 'nuevo' and page.input_value('.sheet [name=nuevo]') == 'Consultorio' and page.input_value('.sheet [name=quien]') == 'part', 'sin ingreso del consultorio, propone crearlo como particular')
    page.keyboard.press('Escape'); page.wait_for_timeout(250)
    check(get(page, 'current') == antes and get(page, 'meta')['schemaVersion'] == 5, 'mirar no cambia los datos ni el esquema')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, h, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'dark')]:
        label = f'consultorio {w} {theme}'
        print(f'\n== Cobros del consultorio (v4.17) {label}')
        ctx, page, errs = new_page(b, w, h, theme=theme, seed=seed(), fecha=F)
        i3 = lambda: get(page, 'current')['ingresos']['i3']
        lk = txt(page, '#app [data-act=consultorio]'); check('Cobros del consultorio' in lk and 'falta $ 200.000' in lk, f'{label}: enlace en Ingresos «{lk}»')
        no_hscroll(page, w, label); page.locator('#ingresos-card').screenshot(path=str(SHOTS / f'v417-ing-{w}-{theme}.png'))
        page.click('#app [data-act=consultorio]'); page.wait_for_selector('.sheet #cons-tot')
        t = txt(page, '#cons-tot'); check('$ 30.000' in t and '$ 50.000' in t and '$ 200.000' in t, f'{label}: totales «{t}»')
        osde = txt(page, '.sheet [data-cons-g="os:osde"]')
        check('falta $ 120.000' in osde and 'hace 41 días' in osde and 'Hace más de un mes' in osde, f'{label}: pendiente de OSDE con días «{osde}»')
        sw = txt(page, '.sheet [data-cons-g="os:swiss medical"]'); check('hace 8 días' in sw and 'Falta cobrar' in sw, f'{label}: Swiss Medical «{sw}»')
        check(page.locator('.sheet [data-cons-g="part"]').count() == 0, f'{label}: sin pendientes de particulares no hay grupo')
        r = txt(page, '.sheet [data-cons-r="os:osde"]'); check('2 cobros' in r and '$ 50.000' in r and '$ 120.000' in r, f'{label}: tabla «{r}»')
        an = txt(page, '.sheet'); check('Octubre 2026' in an and '$ 40.000' in an and '$ 60.000' in an and 'Septiembre 2026' not in an and 'Charla' not in an, f'{label}: meses anteriores y sin los cobros que no son del consultorio')
        page.wait_for_timeout(400); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v417-cons-{w}-{theme}.png'), full_page=True)
        page.click('.sheet .cons-cob summary'); page.wait_for_timeout(150); check('Consulta Pérez' in txt(page, '.sheet .cons-cob') and 'Particular' in txt(page, '.sheet .cons-cob'), f'{label}: ver lo cobrado')
        page.evaluate('PRIV.on=true'); page.click('.sheet button:has-text("Listo")'); page.wait_for_timeout(200); page.click('#app [data-act=consultorio]'); page.wait_for_selector('.sheet #cons-tot')
        check('120.000' not in txt(page, '.sheet') and '•••' in txt(page, '#cons-tot'), f'{label}: respeta «Ocultar montos»'); page.evaluate('PRIV.on=false'); page.click('.sheet button:has-text("Listo")'); page.wait_for_timeout(200)
        page.click('#app [data-act=consultorio]'); page.wait_for_selector('.sheet #cons-tot')
        # Ya lo cobré + Deshacer
        page.click('.sheet [data-cons-ok="i3|c2"]'); page.wait_for_timeout(350)
        check('fc' in i3()['cobros'][1] and 'pend' not in i3()['cobros'][1] and page.evaluate('totals().ingresos') == 1210000 and page.locator('.sheet [data-cons-g="os:osde"]').count() == 0 and '$ 170.000' in txt(page, '#cons-tot'), f'{label}: «Ya lo cobré» y la hoja se actualiza')
        page.click('#toast-undo'); page.wait_for_timeout(300); check(i3()['cobros'][1].get('pend') is True and page.evaluate('totals().ingresos') == 1090000, f'{label}: Deshacer')
        page.click('.sheet button:has-text("Listo")'); page.wait_for_timeout(200); page.click('#app [data-act=consultorio]'); page.wait_for_selector('.sheet #cons-tot')
        # Anotar desde el consultorio: elige el ingreso, pide la obra social, agrupa sin importar mayúsculas
        page.click('.sheet button:has-text("Anotar cobro")'); page.wait_for_selector('.sheet [name=monto]')
        check(page.input_value('.sheet [name=fuente]') == 'i3' and page.input_value('.sheet [name=quien]') == 'part' and not page.is_visible('.sheet [name=os]'), f'{label}: elige «Consultorio Prueba» y particular')
        check(page.evaluate("[...document.querySelectorAll('#cob-os-sugs option')].map(o=>o.value)") == ['OSDE', 'Swiss Medical'], f'{label}: sugiere las obras sociales usadas')
        page.select_option('.sheet [name=quien]', 'os'); page.wait_for_timeout(100); check(page.is_visible('.sheet [name=os]'), f'{label}: con obra social aparece el nombre')
        page.fill('.sheet [name=monto]', '45.000'); page.fill('.sheet [name=desc]', 'Prestaciones noviembre'); page.check('.sheet [name=estado][value=pend]'); page.click('.sheet [type=submit]')
        check('Escribí cuál obra social' in txt(page, '.sheet'), f'{label}: pide la obra social')
        page.fill('.sheet [name=os]', 'osde'); page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en el alta {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v417-alta-{w}-{theme}.png'))
        page.click('.sheet [type=submit]'); page.wait_for_selector('.sheet #cons-tot'); page.wait_for_timeout(250)
        nuevo = i3()['cobros'][-1]; check(nuevo['quien'] == 'os' and nuevo['os'] == 'osde' and nuevo['pend'] is True and nuevo['monto'] == 45000, f'{label}: guardado {nuevo}')
        check('falta $ 165.000' in txt(page, '.sheet [data-cons-g="os:osde"]') and '$ 245.000' in txt(page, '#cons-tot'), f'{label}: vuelve a la hoja y suma en OSDE')
        page.click('#toast-undo'); page.wait_for_timeout(300); check(len(i3()['cobros']) == 5, f'{label}: Deshacer el alta')
        page.click('.sheet button:has-text("Listo")'); page.wait_for_timeout(200); page.click('#app [data-act=consultorio]'); page.wait_for_selector('.sheet #cons-tot')
        # cambiar desde la hoja: de obra social a particular
        page.click('.sheet [data-cons-edit="i3|c3"]'); page.wait_for_selector('.sheet [name=quien]')
        check(page.input_value('.sheet [name=quien]') == 'os' and page.input_value('.sheet [name=os]') == 'Swiss Medical', f'{label}: el cambio trae quién paga')
        page.select_option('.sheet [name=quien]', 'part'); page.click('.sheet [type=submit]'); page.wait_for_selector('.sheet #cons-tot'); page.wait_for_timeout(250)
        c3 = i3()['cobros'][2]; check(c3.get('quien') == 'part' and 'os' not in c3 and page.locator('.sheet [data-cons-g="part"]').count() == 1, f'{label}: pasa a particular {c3}')
        page.keyboard.press('Escape'); page.wait_for_timeout(6300)
        # lista del ingreso, CSV, informe, menú, recarga
        page.click('#app .row-main[data-id=i3]'); page.wait_for_selector('.sheet .cob-l')
        check(page.locator('.sheet .tag.cob-q').count() == 4 and 'OSDE' in txt(page, '.sheet'), f'{label}: la lista del ingreso muestra quién paga')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        csv = page.evaluate("(()=>{ let r=''; const d=download; download=(n,t)=>{ r=t; }; MENU.csv(); download=d; return r; })()")
        check('"Consultorio Prueba · Prestaciones septiembre · OSDE";"";"2026-10-10";"";"120000";"Pendiente"' in csv and '"Consultorio Prueba · Charla";' in csv, f'{label}: CSV')
        check('Prestaciones septiembre · OSDE' in page.evaluate('informeHTML()'), f'{label}: informe')
        page.evaluate("MENU.consultorio()"); page.wait_for_selector('.sheet #cons-tot'); page.keyboard.press('Escape'); page.wait_for_timeout(200)
        page.reload(); page.wait_for_selector('.hero'); check(page.evaluate('consData().tot.pend') == 200000 and get(page, 'meta')['schemaVersion'] == 5, f'{label}: recarga')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()


def ambitos(b):
    """(v4.18, ítem 46, primera parte) Hogar y consultorio: dos resúmenes que suman el mes completo. Sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def g(i, n, m, c): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': c, 'vence': '', 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}
    def seed(cons=True):
        ii = [{'id': 'i1', 'nombre': 'Hospital Uno', 'estimado': 1000000, 'nota': ''}, {'id': 'i2', 'nombre': 'Guardias Dos', 'estimado': 0, 'nota': '', 'eventual': True}]
        gs = [g('g1', 'Alquiler', 400000, 'hogar'), g('g2', 'Luz', 50000, 'servicios')]
        ci = {'i1': {'real': '', 'cobrado': True},
              'i2': {'real': 0, 'cobrado': False, 'cobros': [{'id': 'c1', 'desc': 'Guardia', 'monto': 100000, 'fecha': '2026-11-03'},
                                                              {'id': 'c2', 'desc': 'Consulta', 'monto': 25000, 'fecha': '2026-11-04', 'quien': 'part'},
                                                              {'id': 'c3', 'desc': 'OS', 'monto': 70000, 'fecha': '2026-11-05', 'quien': 'os', 'os': 'OSDE', 'pend': True}]}}
        cg = {'g1': {'real': '', 'pagado': True}, 'g2': {'real': 61000, 'pagado': False}}
        mv = [{'id': 'm1', 'desc': 'Súper', 'monto': 35000, 'categoria': 'comida', 'fecha': '2026-11-05', 'ts': 1}]
        if cons:
            ii.append({'id': 'i3', 'nombre': 'Consultorio Prueba', 'estimado': 300000, 'nota': ''})
            ci['i3'] = {'real': 280000, 'cobrado': True}
            gs.append(g('g3', 'Alquiler de Consultorio', 150000, 'consultorio')); cg['g3'] = {'real': '', 'pagado': False}
            mv.append({'id': 'm2', 'desc': 'Guantes', 'monto': 12000, 'categoria': 'consultorio', 'fecha': '2026-11-06', 'ts': 2})
        return {'config': {'ingresos': ii, 'gastos': gs, 'presupuestos': {}, 'recibos': []},
                'current': {'mesLabel': 'Noviembre 2026', 'gastos': cg, 'ingresos': ci, 'movimientos': mv},
                'history': [], 'meta': {'schemaVersion': 5, 'appVersion': '4.17', 'vistoNovedades': ['4.17'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-20T10:00:00'
    print('\n== Hogar y consultorio (v4.18): cálculo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(), fecha=F)
    d = page.evaluate('ambData()'); t = page.evaluate('totals()')
    h, c = d['hogar'], d['cons']
    check(c['ing'] == 305000 and h['ing'] == 1100000, f"ingresos: consultorio = ingreso «Consultorio…» + cobro particular; hogar = el resto {c['ing']} {h['ing']}")
    check(c['pendCobro'] == 70000, f"lo que falta cobrar de la OS no suma y se muestra aparte {c['pendCobro']}")
    check(c['fijos'] == 150000 and c['variables'] == 12000 and c['falta'] == 150000 and c['res'] == 143000, f"consultorio: fijos, variables, falta pagar y resultado {c}")
    check(h['fijos'] == 461000 and h['variables'] == 35000 and h['falta'] == 61000 and h['res'] == 604000, f"hogar {h}")
    check(round(h['ing'] + c['ing'], 2) == t['ingresos'] and round(h['gastos'] + c['gastos'], 2) == t['gastos'], 'los dos suman exactamente el mes completo')
    check(not errs, f'sin errores {errs}'); ctx.close()
    print('\n== Hogar y consultorio (v4.18): datos de antes, sin nada del consultorio')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(cons=False), fecha=F)
    antes = {k: get(page, k) for k in ('config', 'current')}
    page.evaluate('MENU.ambitos()'); page.wait_for_selector('.sheet #amb-cons')
    check('Ningún gasto tiene la categoría «Consultorio»' in txt(page, '#amb-cons') and '$ 25.000' in txt(page, '#amb-cons'), 'sin gastos del consultorio: pista y solo el cobro particular')
    page.keyboard.press('Escape'); page.wait_for_timeout(250)
    check({k: get(page, k) for k in ('config', 'current')} == antes and get(page, 'meta')['schemaVersion'] == 5, 'mirar no cambia los datos ni el esquema')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, hh, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light'), (1280, 900, 'dark')]:
        label = f'ambitos {w} {theme}'
        print(f'\n== Hogar y consultorio (v4.18) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed(), fecha=F)
        page.click('[data-act=menu]'); page.wait_for_selector('.sheet [data-run=ambitos]')
        m = txt(page, '.sheet [data-run=ambitos]'); check('Hogar y consultorio' in m and 'hogar $ 604.000' in m and 'consultorio $ 143.000' in m, f'{label}: ítem del menú ⋮ «{m}»')
        page.click('.sheet [data-run=ambitos]')
        page.wait_for_selector('.sheet #amb-hogar')
        hg, cs = txt(page, '#amb-hogar'), txt(page, '#amb-cons')
        check('$ 604.000' in hg and '$ 1.100.000' in hg and '$ 61.000' in hg, f'{label}: hogar «{hg[:120]}»')
        check('$ 143.000' in cs and '$ 305.000' in cs and '$ 70.000' in cs and 'Falta cobrar' in cs, f'{label}: consultorio «{cs[:140]}»')
        check('$ 1.405.000' in txt(page, '.sheet .sheet-note'), f'{label}: la nota dice el total del mes')
        page.click('#amb-cons .amb-det summary'); page.wait_for_timeout(150)
        det = txt(page, '#amb-cons .amb-det'); check('Alquiler de Consultorio' in det and 'Guardias Dos · cobros del consultorio' in det and '1 movimiento' in det and 'Súper' not in det, f'{label}: qué entra «{det}»')
        no_hscroll(page, w, label)
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v418-amb-{w}-{theme}.png'), full_page=True)
        page.evaluate('PRIV.on=true'); page.evaluate('MENU.ambitos()'); page.wait_for_selector('.sheet #amb-hogar')
        check('604.000' not in txt(page, '.sheet') and '•••' in txt(page, '#amb-hogar'), f'{label}: respeta «Ocultar montos»'); page.evaluate('PRIV.on=false')
        page.click('.sheet button:has-text("Cobros del consultorio")'); page.wait_for_selector('.sheet #cons-tot'); check(True, f'{label}: lleva a «Cobros del consultorio»')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        page.evaluate('MENU.analisis()'); page.wait_for_selector('.sheet #amb-card')
        ac = txt(page, '#amb-card'); check('$ 604.000' in ac and '$ 143.000' in ac, f'{label}: tarjeta en «Análisis del mes» «{ac}»')
        page.click('#amb-card [data-act=ambitos]'); page.wait_for_selector('.sheet #amb-hogar'); check(True, f'{label}: «Ver detalle» abre la hoja')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        page.reload(); page.wait_for_selector('.hero'); check(page.evaluate('ambData().cons.res') == 143000, f'{label}: recarga')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()


def consres(b):
    """(v4.19, ítem 47) Resultado del consultorio mes a mes. Sin cambio de esquema; al cerrar queda hist[].detalle.amb."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def g(i, n, m, c): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': c, 'vence': '', 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}
    def seed(hist=True):
        ii = [{'id': 'i1', 'nombre': 'Hospital Uno', 'estimado': 1000000, 'nota': ''}, {'id': 'i3', 'nombre': 'Consultorio Prueba', 'estimado': 300000, 'nota': ''}]
        gs = [g('g1', 'Alquiler', 400000, 'hogar'), g('g3', 'Alquiler de Consultorio', 150000, 'consultorio')]
        ci = {'i1': {'real': '', 'cobrado': True}, 'i3': {'real': 280000, 'cobrado': True}}
        cg = {'g1': {'real': '', 'pagado': True}, 'g3': {'real': '', 'pagado': False}}
        mv = [{'id': 'm2', 'desc': 'Guantes', 'monto': 12000, 'categoria': 'consultorio', 'fecha': '2026-11-06', 'ts': 2}]
        hs = []
        if hist:
            hs = [  # más nuevo primero
                {'mesLabel': 'Octubre 2026', 'ingresos': 1250000, 'gastos': 600000, 'ahorro': 650000, 'guardado': '2026-11-01T10:00:00Z',
                 'detalle': {'porCat': {'hogar': 400000, 'consultorio': 200000}, 'amb': {'hogar': {'ing': 1000000, 'fijos': 400000, 'variables': 0}, 'cons': {'ing': 250000, 'fijos': 150000, 'variables': 50000}}}},
                {'mesLabel': 'Septiembre 2026', 'ingresos': 1000000, 'gastos': 400000, 'ahorro': 600000, 'guardado': '2026-10-01T10:00:00Z',
                 'detalle': {'porCat': {'hogar': 400000}, 'amb': {'hogar': {'ing': 1000000, 'fijos': 400000, 'variables': 0}, 'cons': {'ing': 0, 'fijos': 0, 'variables': 0}}}},
                {'mesLabel': 'Agosto 2026', 'ingresos': 1100000, 'gastos': 580000, 'ahorro': 520000, 'guardado': '2026-09-01T10:00:00Z',
                 'detalle': {'porCat': {'hogar': 400000, 'consultorio': 180000},
                             'cobros': {'i2': {'nombre': 'Guardias', 'l': [{'id': 'c1', 'monto': 60000, 'quien': 'part'}, {'id': 'c2', 'monto': 40000, 'quien': 'os', 'os': 'OSDE'}, {'id': 'c3', 'monto': 90000}]}}}},
                {'mesLabel': 'Julio 2026', 'ingresos': 900000, 'gastos': 300000, 'ahorro': 600000, 'guardado': '2026-08-01T10:00:00Z'},
            ]
        return {'config': {'ingresos': ii, 'gastos': gs, 'presupuestos': {}, 'recibos': []},
                'current': {'mesLabel': 'Noviembre 2026', 'gastos': cg, 'ingresos': ci, 'movimientos': mv},
                'history': hs, 'meta': {'schemaVersion': 5, 'appVersion': '4.18', 'vistoNovedades': ['4.18'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-20T10:00:00'
    print('\n== Resultado del consultorio (v4.19): cálculo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(), fecha=F)
    antes = {k: get(page, k) for k in ('config', 'current', 'history')}
    l = page.evaluate('consResMeses()')
    check([o['mes'] for o in l] == ['Noviembre 2026', 'Octubre 2026', 'Agosto 2026'], f"meses: en curso, cerrados con datos; sin los vacíos ni los viejos sin detalle {[o['mes'] for o in l]}")
    check(l[0]['res'] == 118000 and l[0]['actual'] and l[0]['ing'] == 280000 and l[0]['gastos'] == 162000, f'mes en curso = ambData().cons {l[0]}')
    check(l[1] == {'mes': 'Octubre 2026', 'ing': 250000, 'gastos': 200000, 'res': 50000, 'aprox': False}, f'mes con detalle.amb {l[1]}')
    check(l[2]['ing'] == 100000 and l[2]['gastos'] == 180000 and l[2]['res'] == -80000 and l[2]['aprox'], f'mes viejo: porCat.consultorio y cobros con «¿Quién paga?» (sin el cobro sin quién), aprox. {l[2]}')
    st = page.evaluate('consResStats(consResMeses())')
    check(st['prom'] == -15000 and st['gan'] == 1 and st['mejor']['mes'] == 'Octubre 2026' and st['peor']['mes'] == 'Agosto 2026', f"promedio, con ganancia, mejor y peor (sin el mes en curso) {st['prom']} {st['gan']}")
    page.evaluate('MENU.consres()'); page.wait_for_selector('.sheet #cr-tot'); page.keyboard.press('Escape'); page.wait_for_timeout(250)
    check({k: get(page, k) for k in ('config', 'current', 'history')} == antes and get(page, 'meta')['schemaVersion'] == 5, 'mirar no cambia los datos ni el esquema')
    check(not errs, f'sin errores {errs}'); ctx.close()
    print('\n== Resultado del consultorio (v4.19): sin meses cerrados')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(hist=False), fecha=F)
    page.evaluate('MENU.consres()'); page.wait_for_selector('.sheet #cr-tot')
    s0 = txt(page, '.sheet')
    check('Todavía no hay meses cerrados' in s0 and page.locator('.sheet .cr-f').count() == 1 and page.locator('#cr-mp').count() == 0 and 'aprox.' not in s0, 'vacío: pista, solo el mes en curso, sin mejor/peor ni nota')
    page.keyboard.press('Escape'); page.wait_for_timeout(250)
    print('\n== Resultado del consultorio (v4.19): al cerrar el mes se guarda detalle.amb')
    page.evaluate('sheetCerrar()'); page.wait_for_selector('.sheet'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
    h = get(page, 'history')
    a = h[0]['detalle'].get('amb') if h else None
    check(a and a['cons'] == {'ing': 280000, 'fijos': 150000, 'variables': 12000} and a['hogar']['ing'] == 1000000, f'detalle.amb guardado {a}')
    l = page.evaluate('consResMeses()')
    check(len(l) == 2 and l[1]['mes'] == 'Noviembre 2026' and l[1]['res'] == 118000 and not l[1]['aprox'], f'el mes cerrado aparece con su resultado {l}')
    page.click('.nav [data-tab=historial]'); page.wait_for_timeout(200); page.click('.h-head'); page.wait_for_timeout(200)
    check('Consultorio: ingresos $ 280.000' in txt(page, '#app') and 'resultado $ 118.000' in txt(page, '#app'), 'el Historial muestra el resultado del consultorio')
    page.reload(); page.wait_for_selector('.hero'); check(page.evaluate('consResMeses()[1].res') == 118000, 'recarga')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, hh, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light'), (1280, 900, 'dark')]:
        label = f'consres {w} {theme}'
        print(f'\n== Resultado del consultorio (v4.19) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed(), fecha=F)
        page.click('[data-act=menu]'); page.wait_for_selector('.sheet [data-run=consres]')
        m = txt(page, '.sheet [data-run=consres]'); check('Resultado del consultorio' in m and 'Este mes $ 118.000' in m and 'promedio −$ 15.000' in m, f'{label}: ítem del menú ⋮ «{m}»')
        page.click('.sheet [data-run=consres]'); page.wait_for_selector('.sheet #cr-tot')
        tot = txt(page, '#cr-tot'); check('$ 118.000' in tot and '−$ 15.000' in tot and '1 de 2' in tot, f'{label}: arriba «{tot}»')
        mp = txt(page, '#cr-mp'); check('Octubre 2026' in mp and '$ 50.000' in mp and 'Agosto 2026' in mp and '−$ 80.000' in mp, f'{label}: mejor y peor «{mp}»')
        check(page.locator('.sheet .cr-f').count() == 3 and page.locator('.sheet .cr-bar i.neg').count() == 1 and 'aprox.' in txt(page, '[data-cr-mes="Agosto 2026"]') and 'en curso' in txt(page, '.cr-act'), f'{label}: filas, barra roja del negativo, aprox. y en curso')
        check('no quedaron guardados' in txt(page, '.sheet .cr-nota'), f'{label}: nota de aprox.')
        wd = page.evaluate("[...document.querySelectorAll('.sheet .cr-bar i')].map(i=>i.style.width)"); check(wd == ['100%', '42%', '68%'], f'{label}: barras proporcionales {wd}')
        no_hscroll(page, w, label)
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v419-cr-{w}-{theme}.png'), full_page=True)
        page.click('.sheet button:has-text("Hogar y consultorio")'); page.wait_for_selector('.sheet #amb-cons')
        page.click('.sheet [data-amb-mes]'); page.wait_for_selector('.sheet #cr-tot'); check(True, f'{label}: ida y vuelta con «Hogar y consultorio»')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        page.evaluate('PRIV.on=true'); page.evaluate('MENU.consres()'); page.wait_for_selector('.sheet #cr-tot')
        check('118.000' not in txt(page, '.sheet') and page.locator('.sheet .cr-bar').count() == 0, f'{label}: «Ocultar montos» oculta montos y barras'); page.evaluate('PRIV.on=false')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()


def consanual(b):
    """(v4.20, ítem 48) Resumen anual del consultorio para el contador. Sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def g(i, n, m, c): return {'id': i, 'nombre': n, 'estimado': m, 'categoria': c, 'vence': '', 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}
    def seed(hist=True):
        ii = [{'id': 'i1', 'nombre': 'Hospital Uno', 'estimado': 1000000, 'nota': ''}, {'id': 'i3', 'nombre': 'Consultorio Prueba', 'estimado': 300000, 'nota': ''}]
        gs = [g('g1', 'Alquiler', 400000, 'hogar'), g('g3', 'Alquiler de Consultorio', 150000, 'consultorio')]
        ci = {'i1': {'real': '', 'cobrado': True}, 'i3': {'real': 280000, 'cobrado': True}}
        cg = {'g1': {'real': '', 'pagado': True}, 'g3': {'real': '', 'pagado': False}}
        mv = [{'id': 'm2', 'desc': 'Guantes', 'monto': 12000, 'categoria': 'consultorio', 'fecha': '2026-11-06', 'ts': 2}]
        hs = []
        if hist:
            hs = [
                {'mesLabel': 'Octubre 2026', 'ingresos': 1250000, 'gastos': 600000, 'ahorro': 650000, 'guardado': '2026-11-01T10:00:00Z',
                 'detalle': {'porCat': {'hogar': 400000, 'consultorio': 200000}, 'amb': {'hogar': {'ing': 1000000, 'fijos': 400000, 'variables': 0}, 'cons': {'ing': 250000, 'fijos': 150000, 'variables': 50000}},
                             'cobros': {'i1': {'nombre': 'Hospital Uno', 'l': [{'id': 'c9', 'monto': 250000, 'quien': 'os', 'os': 'OSDE'}, {'id': 'c8', 'monto': 5000, 'quien': 'part', 'pend': True}]}}}},
                {'mesLabel': 'Octubre 2026', 'ingresos': 1, 'gastos': 1, 'ahorro': 0, 'guardado': '2026-10-31T10:00:00Z',
                 'detalle': {'amb': {'hogar': {'ing': 0, 'fijos': 0, 'variables': 0}, 'cons': {'ing': 999999, 'fijos': 0, 'variables': 0}}}},
                {'mesLabel': 'Septiembre 2026', 'ingresos': 1000000, 'gastos': 400000, 'ahorro': 600000, 'guardado': '2026-10-01T10:00:00Z',
                 'detalle': {'porCat': {'hogar': 400000}, 'amb': {'hogar': {'ing': 1000000, 'fijos': 400000, 'variables': 0}, 'cons': {'ing': 0, 'fijos': 0, 'variables': 0}}}},
                {'mesLabel': 'Agosto 2026', 'ingresos': 1100000, 'gastos': 580000, 'ahorro': 520000, 'guardado': '2026-09-01T10:00:00Z',
                 'detalle': {'porCat': {'hogar': 400000, 'consultorio': 180000},
                             'cobros': {'i2': {'nombre': 'Guardias', 'l': [{'id': 'c1', 'monto': 60000, 'quien': 'part'}, {'id': 'c2', 'monto': 40000, 'quien': 'os', 'os': 'osde'}, {'id': 'c3', 'monto': 90000}]}}}},
                {'mesLabel': 'Julio 2026', 'ingresos': 900000, 'gastos': 300000, 'ahorro': 600000, 'guardado': '2026-08-01T10:00:00Z'},
                {'mesLabel': 'Diciembre 2025', 'ingresos': 900000, 'gastos': 300000, 'ahorro': 600000, 'guardado': '2026-01-01T10:00:00Z',
                 'detalle': {'amb': {'hogar': {'ing': 800000, 'fijos': 280000, 'variables': 0}, 'cons': {'ing': 100000, 'fijos': 20000, 'variables': 0}}}},
            ]
        return {'config': {'ingresos': ii, 'gastos': gs, 'presupuestos': {}, 'recibos': []},
                'current': {'mesLabel': 'Noviembre 2026', 'gastos': cg, 'ingresos': ci, 'movimientos': mv},
                'history': hs, 'meta': {'schemaVersion': 5, 'appVersion': '4.19', 'vistoNovedades': ['4.19'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-20T10:00:00'
    print('\n== Resumen anual del consultorio (v4.20): cálculo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(), fecha=F)
    antes = {k: get(page, k) for k in ('config', 'current', 'history')}
    check(page.evaluate('consAnualAnios()') == [2026, 2025], 'años con datos, el más nuevo primero')
    d = page.evaluate('consAnualData(2026)')
    hay = [o['nombre'] for o in d['meses'] if o['hay']]
    check(len(d['meses']) == 12 and hay == ['Agosto', 'Octubre', 'Noviembre'], f'12 meses; con datos: los que tienen algo del consultorio {hay}')
    nov, octu, ago = d['meses'][10], d['meses'][9], d['meses'][7]
    check(nov['actual'] and nov['ing'] == 280000 and nov['fijos'] == 150000 and nov['variables'] == 12000 and nov['res'] == 118000, f'mes en curso {nov}')
    check(octu['ing'] == 250000 and octu['fijos'] == 150000 and octu['variables'] == 50000 and not octu['aprox'], f'mes repetido en el historial: vale el más nuevo {octu["ing"]}')
    check(ago['aprox'] and ago['fijos'] is None and ago['gastos'] == 180000 and ago['ing'] == 100000, f'mes viejo aprox. {ago}')
    t = d['tot']
    check(t['ing'] == 630000 and t['gastos'] == 542000 and t['res'] == 88000 and t['n'] == 3 and t['aprox'], f'totales {t}')
    check(d['quien'] == [{'n': 'OSDE', 'v': 290000, 'meses': 2}, {'n': 'Particular', 'v': 60000, 'meses': 1}], f'por quién paga (sin pendientes ni sin quién; OSDE y osde juntos) {d["quien"]}')
    d25 = page.evaluate('consAnualData(2025)')
    check(d25['tot']['ing'] == 100000 and d25['tot']['res'] == 80000 and not d25['tot']['aprox'] and d25['meses'][11]['hay'], f'2025 {d25["tot"]}')
    csv = page.evaluate('consAnualCSV(consAnualData(2026))')
    lin = csv.lstrip('\ufeff').split('\n')
    check(csv.startswith('\ufeff') and lin[2] == '"Mes";"Ingresos";"Gastos fijos";"Gastos variables";"Gastos totales";"Resultado";"Nota"', f'CSV: BOM y encabezado {lin[2]}')
    check('"Noviembre 2026";"280000";"150000";"12000";"162000";"118000";"Mes en curso' in csv, 'CSV: mes en curso con sus columnas')
    check('"Agosto 2026";"100000";"";"";"180000";"-80000";"Aproximado' in csv and '"Enero 2026";"";"";"";"";"";"Sin datos"' in csv, 'CSV: mes aprox. y mes sin datos')
    check('"Total";"630000";"";"";"542000";"88000"' in csv and '"OSDE";"290000";"2"' in csv and 'Montos en pesos' in csv, 'CSV: total, por quién paga y nota')
    check(page.evaluate("csvNum(1234.5)") == '1234,5', 'CSV: coma decimal')
    page.evaluate('MENU.consanual()'); page.wait_for_selector('.sheet #ca-tot'); page.keyboard.press('Escape'); page.wait_for_timeout(250)
    check({k: get(page, k) for k in ('config', 'current', 'history')} == antes and get(page, 'meta')['schemaVersion'] == 5, 'mirar no cambia los datos ni el esquema')
    check(not errs, f'sin errores {errs}'); ctx.close()
    print('\n== Resumen anual del consultorio (v4.20): sin datos')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(hist=False) | {'current': {'mesLabel': 'Noviembre 2026', 'gastos': {}, 'ingresos': {}, 'movimientos': []}, 'config': {'ingresos': [], 'gastos': [], 'presupuestos': {}, 'recibos': []}}, fecha=F)
    page.evaluate('MENU.consanual()'); page.wait_for_selector('.sheet #ca-tot')
    check('Todavía no hay datos del consultorio en 2026' in txt(page, '.sheet') and page.locator('.ca-anios').count() == 0, 'vacío: pista y sin selector de año')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, hh, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light'), (1280, 900, 'dark')]:
        label = f'consanual {w} {theme}'
        print(f'\n== Resumen anual del consultorio (v4.20) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed(), fecha=F)
        page.click('[data-act=menu]'); page.wait_for_selector('.sheet [data-run=consanual]')
        m = txt(page, '.sheet [data-run=consanual]'); check('Resumen anual del consultorio' in m and '2026: resultado $ 88.000' in m, f'{label}: ítem del menú «{m}»')
        page.click('.sheet [data-run=consanual]'); page.wait_for_selector('.sheet #ca-tot')
        tot = txt(page, '#ca-tot'); check('$ 630.000' in tot and '$ 542.000' in tot and '$ 88.000' in tot, f'{label}: totales «{tot}»')
        check(page.locator('.ca-t tbody tr').count() == 12 and page.locator('.ca-t tr.ca-sin').count() == 9, f'{label}: 12 filas, 9 sin datos')
        check('en curso' in txt(page, '[data-ca-m="10"]') and 'aprox.' in txt(page, '[data-ca-m="7"]') and '−$ 80.000' in txt(page, '[data-ca-m="7"]'), f'{label}: en curso, aprox. y negativo')
        q = txt(page, '#ca-quien'); check('OSDE' in q and '$ 290.000' in q and 'Particular' in q, f'{label}: por quién paga «{q}»')
        sw = page.evaluate("(e=>[e.scrollWidth,e.clientWidth])(document.querySelector('.ca-tw'))")
        check(sw[0] <= sw[1], f'{label}: la tabla entra sin desplazarse {sw}')
        no_hscroll(page, w, label)
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v420-ca-{w}-{theme}.png'), full_page=True)
        with page.expect_download() as dl:
            page.click('.sheet button:has-text("Descargar para el contador")')
        dd = dl.value; raw = open(dd.path(), 'rb').read().decode('utf-8')
        check(dd.suggested_filename == 'Consultorio-2026-resumen-anual.csv' and '"Total";"630000"' in raw, f'{label}: descarga {dd.suggested_filename}')
        check(page.locator('.sheet #ca-tot').count() == 1, f'{label}: la hoja queda abierta después de descargar')
        page.click('.sheet [data-ca-anio="2025"]'); page.wait_for_timeout(200)
        check(page.evaluate("document.querySelector('form.sheet').dataset.consanual") == '2025' and '$ 80.000' in txt(page, '#ca-tot') and page.locator('.sheet [data-ca-anio="2025"][aria-pressed=true]').count() == 1, f'{label}: cambiar a 2025')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        page.evaluate('MENU.consres()'); page.wait_for_selector('.sheet #cr-tot'); page.click('.sheet [data-cr-anual]'); page.wait_for_selector('.sheet #ca-tot'); check(True, f'{label}: se llega desde «Resultado del consultorio»')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        page.evaluate('PRIV.on=true'); page.evaluate('MENU.consanual()'); page.wait_for_selector('.sheet #ca-tot')
        check('630.000' not in txt(page, '.sheet'), f'{label}: «Ocultar montos» oculta los montos'); page.evaluate('PRIV.on=false')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()


def ahorrotend(b):
    """(v4.21, ítem 52) Tendencia del ahorro de los últimos 12 meses. Solo lee: sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def h(mes, ing, ah, **kw): return {'mesLabel': mes, 'ingresos': ing, 'gastos': ing - ah, 'ahorro': ah, 'guardado': '2026-01-01T10:00:00Z'} | kw
    def seed(hs):
        return {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Hospital Uno', 'estimado': 1000000, 'nota': ''}],
                           'gastos': [{'id': 'g1', 'nombre': 'Alquiler', 'estimado': 400000, 'categoria': 'hogar', 'vence': '', 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}], 'presupuestos': {}, 'recibos': []},
                'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'g1': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
                'history': hs, 'meta': {'schemaVersion': 5, 'appVersion': '4.20', 'vistoNovedades': ['4.20'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    HS = [h('Octubre 2026', 1000000, 300000, ahorroReal=300000, ahorroProyectado=280000), h('Octubre 2026', 5, 999999, gastos=0),
          h('Septiembre 2026', 1000000, 200000), h('Agosto 2026', 1000000, -100000), h('Julio 2026', 800000, 100000),
          h('Junio 2026', 1000000, 150000), h('Mayo 2026', 500000, 50000)]
    F = '2026-11-20T10:00:00'
    print('\n== Tendencia del ahorro (v4.21): cálculo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(HS), fecha=F)
    antes = {k: get(page, k) for k in ('config', 'current', 'history')}
    l = page.evaluate('ahorroMeses()')
    check([o['mes'] for o in l] == ['Mayo 2026', 'Junio 2026', 'Julio 2026', 'Agosto 2026', 'Septiembre 2026', 'Octubre 2026'], f'meses ordenados, sin repetidos {[o["mes"] for o in l]}')
    check(l[-1]['ahorro'] == 300000 and l[-1]['real'] and l[0]['pct'] == 10, f'mes repetido: vale el más nuevo; real y % {l[-1]}')
    st = page.evaluate('ahorroTend()')
    check(st['n'] == 6 and abs(st['prom'] - 116666.67) < 0.01 and st['total'] == 700000 and abs(st['pct'] - 700000 / 5300000 * 100) < 1e-6, f'promedio, total y % {st}')
    check(abs(st['pend'] - 34285.71) < 0.01 and st['tend'] == 'sube', f'pendiente {st["pend"]} {st["tend"]}')
    check(abs(st['ult3'] - 133333.33) < 0.01 and st['ant3'] == 100000, f'últimos 3 contra 3 anteriores {st["ult3"]} {st["ant3"]}')
    check(st['mejor']['mes'] == 'Octubre 2026' and st['peor']['mes'] == 'Agosto 2026' and st['neg'] == 1, 'mejor, peor y meses negativos')
    act = page.evaluate('ahorroActual()')
    check(act['actual'] and act['ahorro'] == 600000 and act['mes'] == 'Noviembre 2026', f'mes en curso proyectado {act}')
    check(page.evaluate("ahorroTend([{k:1,ahorro:100,ing:1000},{k:2,ahorro:100,ing:1000},{k:3,ahorro:101,ing:1000}]).tend") == 'estable', 'cambio chico: estable')
    check(page.evaluate("ahorroTend([{k:1,ahorro:300,ing:1000},{k:2,ahorro:200,ing:1000},{k:3,ahorro:100,ing:1000}]).tend") == 'baja', 'baja')
    page.evaluate('MENU.ahorrotend()'); page.wait_for_selector('.sheet #at-tot'); page.keyboard.press('Escape'); page.wait_for_timeout(250)
    check({k: get(page, k) for k in ('config', 'current', 'history')} == antes and get(page, 'meta')['schemaVersion'] == 5, 'mirar no cambia los datos ni el esquema')
    check(not errs, f'sin errores {errs}'); ctx.close()
    print('\n== Tendencia del ahorro (v4.21): más de 12 meses, pocos meses y vacío')
    meses = ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre']
    largo = [h(f'{meses[m]} {y}', 1000000, 1000 * (y * 12 + m)) for y in (2025, 2026) for m in range(12) if (y, m) < (2026, 10)][::-1]
    ctx, page, errs = new_page(b, 390, 844, seed=seed(largo), fecha=F)
    l = page.evaluate('ahorroMeses()')
    check(len(largo) == 22 and len(l) == 12 and l[0]['mes'] == 'Noviembre 2025' and l[-1]['mes'] == 'Octubre 2026', f'se queda con los últimos 12 ({l[0]["mes"]} a {l[-1]["mes"]})')
    check(not errs, f'sin errores {errs}'); ctx.close()
    ctx, page, errs = new_page(b, 390, 844, seed=seed(HS[:2]), fecha=F)
    page.evaluate('MENU.ahorrotend()'); page.wait_for_selector('.sheet #at-tot')
    check(page.locator('#at-pocos').count() == 1 and page.locator('#at-comp').count() == 0 and '—' in txt(page, '#at-tend'), 'un mes: sin tendencia, con la pista')
    check(not errs, f'sin errores {errs}'); ctx.close()
    ctx, page, errs = new_page(b, 390, 844, seed=seed([]), fecha=F)
    page.evaluate('MENU.ahorrotend()'); page.wait_for_selector('.sheet .at-vacio')
    check('Todavía no cerraste ningún mes' in txt(page, '.sheet') and '$ 600.000' in txt(page, '.sheet'), 'vacío: pista y lo proyectado de este mes')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, hh, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light'), (1280, 900, 'dark')]:
        label = f'ahorrotend {w} {theme}'
        print(f'\n== Tendencia del ahorro (v4.21) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed(HS), fecha=F)
        page.click('[data-act=menu]'); page.wait_for_selector('.sheet [data-run=ahorrotend]')
        m = txt(page, '.sheet [data-run=ahorrotend]'); check('Tendencia del ahorro' in m and 'Promedio $ 116.667 por mes' in m and 'sube' in m, f'{label}: ítem del menú «{m}»')
        page.click('.sheet [data-run=ahorrotend]'); page.wait_for_selector('.sheet #at-tot')
        tot = txt(page, '#at-tot'); check('$ 116.667' in tot and '13,2 %' in tot and 'Sube' in tot and '$ 34.286 por mes' in tot, f'{label}: totales «{tot}»')
        check(page.locator('.at-chart polyline').count() == 1 and page.locator('.at-chart circle').count() == 7 and page.locator('.at-chart .at-rec').count() == 1, f'{label}: línea, 6 puntos + en curso y tendencia')
        c = txt(page, '#at-comp'); check('$ 133.333' in c and '$ 33.333 más' in c, f'{label}: comparación «{c}»')
        e = txt(page, '#at-extremos'); check('Octubre 2026' in e and 'Agosto 2026' in e and '−$ 100.000' in e, f'{label}: mejor y peor «{e}»')
        check(page.locator('.ca-t tbody tr').count() == 7 and 'en curso' in txt(page, '.ca-t tbody tr:first-child') and 'real' in txt(page, f'[data-at-k="{2026*12+9}"]'), f'{label}: tabla con el mes en curso arriba y «real»')
        sw = page.evaluate("(e=>[e.scrollWidth,e.clientWidth])(document.querySelector('.sheet .ca-tw'))")
        check(sw[0] <= sw[1], f'{label}: la tabla entra sin desplazarse {sw}')
        no_hscroll(page, w, label)
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v421-at-{w}-{theme}.png'), full_page=True)
        page.click('.sheet button:has-text("Ver historial")'); page.wait_for_selector('#hist-at')
        check('Tendencia del ahorro · Sube' in txt(page, '#hist-at'), f'{label}: enlace en el Historial')
        page.click('#hist-at'); page.wait_for_selector('.sheet #at-tot'); check(True, f'{label}: se abre desde el Historial')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        page.evaluate('PRIV.on=true'); page.evaluate('MENU.ahorrotend()'); page.wait_for_selector('.sheet #at-tot')
        check('116.667' not in txt(page, '.sheet'), f'{label}: «Ocultar montos» oculta los montos'); page.evaluate('PRIV.on=false')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()


def reales(b):
    """(v4.22, ítem 56) Valores reales con un índice que carga el usuario. config.indice opcional: sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def h(mes, ing, ah): return {'mesLabel': mes, 'ingresos': ing, 'gastos': ing - ah, 'ahorro': ah, 'guardado': '2026-01-01T10:00:00Z'}
    def seed(hs, indice=None):
        c = {'ingresos': [{'id': 'i1', 'nombre': 'Hospital Uno', 'estimado': 1000000, 'nota': ''}],
             'gastos': [{'id': 'g1', 'nombre': 'Alquiler', 'estimado': 400000, 'categoria': 'hogar', 'vence': '', 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}], 'presupuestos': {}, 'recibos': []}
        if indice is not None: c['indice'] = indice
        return {'config': c, 'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'g1': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
                'history': hs, 'meta': {'schemaVersion': 5, 'appVersion': '4.21', 'vistoNovedades': ['4.21'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    HS = [h('Octubre 2026', 1000000, 200000), h('Septiembre 2026', 1000000, 100000), h('Agosto 2026', 1000000, -50000)]
    IDX = {'nombre': 'IPC INDEC', 'v': {'2026-08': 100, '2026-09': 110, '2026-11': 125, 'basura': 5, '2026-13': 3, '2026-10x': 1, '2026-07': -4}}
    F = '2026-11-20T10:00:00'
    print('\n== Valores reales (v4.22): limpieza y cálculo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(HS, IDX), fecha=F)
    ci = page.evaluate('config.indice')
    check(ci == {'nombre': 'IPC INDEC', 'v': {'2026-08': 100, '2026-09': 110, '2026-11': 125}}, f'limpieza del índice {ci}')
    d = page.evaluate('realData()')
    check(d['base']['key'] == '2026-11' and d['n'] == 3 and d['nCon'] == 2 and d['faltan'] == 1, f'base el mes en curso; falta octubre {d["base"]["key"]} {d["nCon"]} {d["faltan"]}')
    r = {o['key']: o['ahorroR'] for o in d['l']}
    check(r['2026-08'] == -62500 and abs(r['2026-09'] - 113636.36) < 0.01 and r['2026-10'] is None and r['2026-11'] == 600000, f'conversión {r}')
    check(d['nom'] == 50000 and abs(d['real'] - 51136.36) < 0.01 and abs(d['infl'] - 25) < 1e-9, f'totales {d["nom"]} {d["real"]} {d["infl"]}')
    check(page.evaluate("(limpiarIndice(config), config.indice.v['2026-08'])") == 100, 'limpiar dos veces no cambia nada')
    check(page.evaluate("(()=>{const c={indice:{nombre:' ',v:{}}}; limpiarIndice(c); return 'indice' in c;})()") is False, 'índice vacío se quita')
    check(get(page, 'meta')['schemaVersion'] == 5, 'sin cambio de esquema')
    check(not errs, f'sin errores {errs}'); ctx.close()
    print('\n== Valores reales (v4.22): sin índice, sin meses y datos viejos')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(HS), fecha=F)
    antes = {k: get(page, k) for k in ('config', 'current', 'history')}
    check('indice' not in antes['config'], 'datos viejos: no se agrega nada')
    page.evaluate('MENU.reales()'); page.wait_for_selector('.sheet .vr-vacio')
    check('Falta cargar el índice' in txt(page, '.sheet') and 'no trae índices' in txt(page, '.sheet'), 'sin índice: explica y no inventa')
    page.keyboard.press('Escape'); page.wait_for_timeout(250)
    check({k: get(page, k) for k in ('config', 'current', 'history')} == antes, 'mirar no cambia los datos')
    check(not errs, f'sin errores {errs}'); ctx.close()
    print('\n== Valores reales (v4.22): cargar, avisar, Deshacer y recargar')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(HS), fecha=F)
    page.evaluate('MENU.reales()'); page.wait_for_selector('.sheet .vr-vacio')
    page.click('.sheet button:has-text("Cargar índice")'); page.wait_for_selector('.sheet [name="ix_2026-08"]')
    check(page.locator('.sheet .vr-fields input').count() == 4, 'un campo por mes (3 cerrados + en curso)')
    page.fill('[name=nombre]', 'IPC'); page.fill('[name="ix_2026-08"]', 'abc'); page.click('.sheet button:has-text("Guardar")'); page.wait_for_timeout(200)
    check('mayor a 0' in txt(page, '.sheet'), 'valor inválido: error en línea')
    page.fill('[name="ix_2026-08"]', '1.000'); page.fill('[name="ix_2026-09"]', '1.100,5'); page.fill('[name="ix_2026-10"]', '2.500'); page.fill('[name="ix_2026-11"]', '2.600')
    page.click('.sheet button:has-text("Guardar")'); page.wait_for_timeout(200)
    check('¿está bien?' in txt(page, '.sheet') and page.locator('.sheet button:has-text("Guardar igual")').count() == 1, 'salto grande: pregunta antes de guardar')
    page.fill('[name="ix_2026-10"]', '1.200'); page.fill('[name="ix_2026-11"]', '1.300'); page.click('.sheet button:has-text("Guardar")'); page.wait_for_selector('.sheet #vr-tot')
    gi = get(page, 'config')['indice']
    check(gi == {'nombre': 'IPC', 'v': {'2026-08': 1000, '2026-09': 1100.5, '2026-10': 1200, '2026-11': 1300}}, f'guardado en el dispositivo {gi}')
    page.click('.sheet button:has-text("Cargar índice")'); page.wait_for_selector('.sheet [name="ix_2026-11"]')
    check(page.input_value('[name="ix_2026-09"]') == '1100,5', 'el campo muestra el valor guardado con coma')
    page.fill('[name="ix_2026-11"]', '2.600'); page.click('.sheet button:has-text("Guardar")'); page.wait_for_selector('.sheet button:has-text("Guardar igual")')
    page.click('.sheet button:has-text("Guardar igual")'); page.wait_for_selector('.sheet #vr-tot')
    check(get(page, 'config')['indice']['v']['2026-11'] == 2600, '«Guardar igual» guarda el salto grande')
    page.click('#toast button'); page.wait_for_timeout(400)
    check(get(page, 'config')['indice']['v']['2026-11'] == 1300, 'Deshacer vuelve al valor anterior')
    page.reload(); page.wait_for_selector('.hero'); page.evaluate('MENU.reales()'); page.wait_for_selector('.sheet #vr-tot')
    check('IPC' in txt(page, '.sheet-note') and '1 mes' not in txt(page, '.sheet'), 'recarga: el índice sigue')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, hh, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light'), (1280, 900, 'dark')]:
        label = f'reales {w} {theme}'
        print(f'\n== Valores reales (v4.22) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed(HS, IDX), fecha=F)
        page.click('[data-act=menu]'); page.wait_for_selector('.sheet [data-run=reales]')
        m = txt(page, '.sheet [data-run=reales]'); check('Valores reales' in m and 'Noviembre 2026' in m and 'IPC INDEC' in m, f'{label}: ítem del menú «{m}»')
        page.click('.sheet [data-run=reales]'); page.wait_for_selector('.sheet #vr-tot')
        tot = txt(page, '#vr-tot'); check('$ 50.000' in tot and '$ 51.136' in tot and '25,0 %' in tot and '2 de 3' in tot, f'{label}: totales «{tot}»')
        check('Falta el índice' in txt(page, '[data-vr-k="2026-10"]') and '−$ 62.500' in txt(page, '[data-vr-k="2026-08"]') and page.locator('#vr-faltan').count() == 1, f'{label}: tabla y aviso del mes sin índice')
        sw = page.evaluate("(e=>[e.scrollWidth,e.clientWidth])(document.querySelector('.sheet .ca-tw'))"); check(sw[0] <= sw[1], f'{label}: la tabla entra {sw}')
        no_hscroll(page, w, label)
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v422-vr-{w}-{theme}.png'), full_page=True)
        page.click('.sheet button:has-text("Cargar índice")'); page.wait_for_selector('.sheet [name="ix_2026-11"]')
        page.wait_for_timeout(400); no_hscroll(page, w, label + ' cargar'); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA al cargar {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v422-idx-{w}-{theme}.png'), full_page=True)
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        page.evaluate('MENU.ahorrotend()'); page.wait_for_selector('#at-reales'); page.click('#at-reales'); page.wait_for_selector('.sheet #vr-tot'); check(True, f'{label}: se abre desde Tendencia del ahorro')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        page.evaluate('PRIV.on=true'); page.evaluate('MENU.reales()'); page.wait_for_selector('.sheet #vr-tot')
        check('51.136' not in txt(page, '.sheet') and '62.500' not in txt(page, '.sheet'), f'{label}: «Ocultar montos» oculta los montos'); page.evaluate('PRIV.on=false')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()


def anual(b):
    """(v4.23, ítem 60) Resumen anual: totales, mejor y peor mes, por categoría. Solo lee: sin cambio de esquema."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    def h(mes, ing, ah, pc=None, **kw):
        d = {'mesLabel': mes, 'ingresos': ing, 'gastos': ing - ah, 'ahorro': ah, 'guardado': '2026-01-01T10:00:00Z'} | kw
        if pc is not None: d['detalle'] = {'porCat': pc}
        return d
    def seed(hs):
        return {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Hospital Uno', 'estimado': 1000000, 'nota': ''}],
                           'gastos': [{'id': 'g1', 'nombre': 'Alquiler', 'estimado': 400000, 'categoria': 'hogar', 'vence': '', 'nota': '', 'frecuencia': 'mensual', 'mesPago': None, 'debito': False}], 'presupuestos': {}, 'recibos': []},
                'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'g1': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
                'history': hs, 'meta': {'schemaVersion': 5, 'appVersion': '4.22', 'vistoNovedades': ['4.22'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    HS = [h('Octubre 2026', 1000000, 300000, {'hogar': 400000, 'comida': 300000}, ahorroReal=300000),
          h('Octubre 2026', 5, 999999, {'hogar': 1}, gastos=0),
          h('Septiembre 2026', 1000000, -50000, {'hogar': 400000, 'servicios': 150000, 'raro': 500000}),
          h('Agosto 2026', 900000, 100000),
          h('Diciembre 2025', 700000, 70000, {'hogar': 630000})]
    F = '2026-11-20T10:00:00'
    print('\n== Resumen anual (v4.23): cálculo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed(HS), fecha=F)
    antes = {k: get(page, k) for k in ('config', 'current', 'history')}
    check(page.evaluate('anualAnios()') == [2026, 2025], 'años con datos, el más nuevo primero')
    d = page.evaluate('anualData(2026)')
    t = d['tot']
    check(len(d['meses']) == 12 and t['n'] == 4 and t['nCerr'] == 3 and t['actual'], f'12 meses, 4 con datos (3 cerrados + en curso) {t}')
    check(t['ing'] == 3900000 and t['ahorro'] == 950000 and t['gastos'] == 2950000, f'totales con el mes en curso y sin el mes repetido {t}')
    check(abs(t['pct'] - 950000 / 3900000 * 100) < 1e-9, '% ahorrado')
    check(d['mejor']['nombre'] == 'Octubre' and d['peor']['nombre'] == 'Septiembre' and abs(d['prom'] - 116666.67) < 0.01, f'mejor, peor y promedio sin el mes en curso {d["prom"]}')
    cats = {c['k']: c['v'] for c in d['cats']}
    check(cats == {'hogar': 1200000, 'comida': 300000, 'otros': 500000, 'servicios': 150000}, f'por categoría (desconocida → Otros, en curso suma) {cats}')
    check(d['cats'][0]['k'] == 'hogar' and d['cats'][0]['meses'] == 3 and d['sinCat'] == 1 and d['nCat'] == 3, 'orden, meses y mes sin detalle')
    check(abs(sum(c['pct'] for c in d['cats']) - 100) < 1e-6, 'los % suman 100')
    d5 = page.evaluate('anualData(2025)')
    check(d5['tot']['n'] == 1 and d5['mejor'] is None and d5['prom'] == 70000, f'2025: un solo mes, sin mejor/peor {d5["tot"]}')
    csv = page.evaluate('anualCSV(anualData(2026))')
    check('"Total";"3900000";"2950000";"950000"' in csv and '"Hogar";"1200000"' in csv and '"Enero 2026";"";"";"";"Sin datos"' in csv, 'CSV con total, categorías y meses sin datos')
    page.evaluate('MENU.anual()'); page.wait_for_selector('.sheet #an-tot'); page.keyboard.press('Escape'); page.wait_for_timeout(250)
    check({k: get(page, k) for k in ('config', 'current', 'history')} == antes and get(page, 'meta')['schemaVersion'] == 5, 'mirar no cambia los datos ni el esquema')
    check(not errs, f'sin errores {errs}'); ctx.close()
    print('\n== Resumen anual (v4.23): sin meses cerrados')
    ctx, page, errs = new_page(b, 390, 844, seed=seed([]), fecha=F)
    page.evaluate('MENU.anual()'); page.wait_for_selector('.sheet #an-tot')
    check(page.locator('#an-pocos').count() == 1 and page.locator('.ca-anios').count() == 0 and '$ 600.000' in txt(page, '#an-tot'), 'solo el mes en curso: pista y totales')
    check(page.locator('[data-an-cat=hogar]').count() == 1, 'categorías del mes en curso')
    check(not errs, f'sin errores {errs}'); ctx.close()
    for w, hh, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light'), (1280, 900, 'dark')]:
        label = f'anual {w} {theme}'
        print(f'\n== Resumen anual (v4.23) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed(HS), fecha=F)
        page.click('[data-act=menu]'); page.wait_for_selector('.sheet [data-run=anual]')
        m = txt(page, '.sheet [data-run=anual]'); check('Resumen anual' in m and '2026: ahorro $ 950.000' in m and 'mejor mes octubre' in m, f'{label}: ítem del menú «{m}»')
        page.click('.sheet [data-run=anual]'); page.wait_for_selector('.sheet #an-tot')
        tot = txt(page, '#an-tot'); check('$ 3.900.000' in tot and '$ 2.950.000' in tot and '$ 950.000' in tot and '24,4 %' in tot, f'{label}: totales «{tot}»')
        e = txt(page, '#an-extremos'); check('Octubre' in e and 'Septiembre' in e and '−$ 50.000' in e and '$ 116.667' in e, f'{label}: mejor, peor y promedio «{e}»')
        check(page.locator('#an-cats li').count() == 4 and '56 %' in txt(page, '[data-an-cat=hogar]') and page.locator('#an-sincat').count() == 1, f'{label}: categorías con % y aviso del mes sin detalle')
        check(page.locator('.ca-t tbody tr').count() == 12 and page.locator('.ca-t tbody tr.ca-sin').count() == 8 and 'en curso' in txt(page, '[data-an-m="10"]') and 'real' in txt(page, '[data-an-m="9"]'), f'{label}: tabla de 12 meses')
        sw = page.evaluate("(e=>[e.scrollWidth,e.clientWidth])(document.querySelector('.sheet .ca-tw'))"); check(sw[0] <= sw[1], f'{label}: la tabla entra {sw}')
        no_hscroll(page, w, label)
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v423-an-{w}-{theme}.png'), full_page=True)
        page.click('.sheet [data-an-anio="2025"]'); page.wait_for_timeout(200)
        check(page.evaluate("document.querySelector('form.sheet').dataset.anual") == '2025' and '$ 700.000' in txt(page, '#an-tot') and page.locator('#an-pocos').count() == 1, f'{label}: cambia a 2025')
        with page.expect_download() as dl: page.click('.sheet button:has-text("Descargar CSV")')
        check(dl.value.suggested_filename == 'Resumen-anual-2025.csv', f'{label}: descarga el CSV del año elegido')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        page.evaluate("ui.tab='historial'; render()"); page.wait_for_selector('#hist-an'); page.click('#hist-an'); page.wait_for_selector('.sheet #an-tot'); check(True, f'{label}: se abre desde el Historial')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        page.evaluate('PRIV.on=true'); page.evaluate('MENU.anual()'); page.wait_for_selector('.sheet #an-tot')
        check('950.000' not in txt(page, '.sheet') and '1.200.000' not in txt(page, '.sheet'), f'{label}: «Ocultar montos» oculta los montos'); page.evaluate('PRIV.on=false')
        page.keyboard.press('Escape'); page.wait_for_timeout(250)
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()


def etiquetas(b):
    """(v4.24, ítem 62) Etiquetas libres en los movimientos: campo opcional etq, limpieza, # en la descripción, hoja del movimiento,
    filtro, «Repetir», hoja «Etiquetas», cierre (detalle.etq), CSV, respaldo; 390/1280 claro/oscuro."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    filas = lambda page: page.evaluate("[...document.querySelectorAll('#app .row[data-key^=m-]')].map(e=>e.dataset.key.slice(2))")
    movs = [{'id': 'm1', 'desc': 'Hotel de prueba', 'monto': 300000, 'categoria': 'hogar', 'fecha': '2026-11-03', 'ts': 1, 'etq': ['#Vacaciones', 'vacaciones', 'Año nuevo!', '', 7, 'b', 'c', 'd', 'e']},
            {'id': 'm2', 'desc': 'Cena de prueba', 'monto': 50000, 'categoria': 'comida', 'fecha': '2026-11-04', 'ts': 2, 'etq': ['vacaciones']},
            {'id': 'm3', 'desc': 'Juguete de prueba', 'monto': 20000, 'categoria': 'ocio', 'fecha': '2026-11-05', 'ts': 3, 'etq': ['regalos']},
            {'id': 'm4', 'desc': 'Súper de prueba', 'monto': 30000, 'categoria': 'comida', 'fecha': '2026-11-06', 'ts': 4, 'etq': 'no es lista'},
            {'id': 'm5', 'desc': 'Nafta de prueba', 'monto': 10000, 'categoria': 'transporte', 'fecha': '2026-11-07', 'ts': 5, 'etq': ['###', '']}]
    hs = [{'mesLabel': 'Octubre 2026', 'ingresos': 900000, 'gastos': 500000, 'ahorro': 400000, 'guardado': '2026-11-01T10:00:00Z', 'detalle': {'porCat': {'comida': 1}, 'etq': {'regalos': {'t': 15000, 'n': 2, 'porCat': {'ocio': 15000}}, 'cumple': {'t': 8000, 'n': 1, 'porCat': {}}}}},
          {'mesLabel': 'Octubre 2026', 'ingresos': 1, 'gastos': 1, 'ahorro': 0, 'guardado': '2026-10-01T10:00:00Z', 'detalle': {'etq': {'regalos': {'t': 999999, 'n': 9}}}},
          {'mesLabel': 'Septiembre 2026', 'ingresos': 900000, 'gastos': 500000, 'ahorro': 400000, 'guardado': '2026-10-01T10:00:00Z', 'detalle': {'etq': {'regalos': {'t': 5000, 'n': 1}, 'roto': 'x', 'cero': {'t': 0}}}},
          {'mesLabel': 'Agosto 2026', 'ingresos': 900000, 'gastos': 500000, 'ahorro': 400000, 'guardado': '2026-09-01T10:00:00Z'}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': [], 'presupuestos': {}, 'recibos': []},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': movs},
            'history': hs, 'meta': {'schemaVersion': 5, 'appVersion': '4.23', 'vistoNovedades': ['4.23'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    print('\n== Etiquetas (v4.24): limpieza y cálculo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    ms = {m['id']: m for m in page.evaluate('current.movimientos')}
    check(ms['m1'].get('etq') == ['vacaciones', 'anonuevo', 'b', 'c', 'd'], f"limpieza: sin #, tildes ni repetidas, hasta 5 {ms['m1'].get('etq')}")
    check('etq' not in ms['m4'] and 'etq' not in ms['m5'] and ms['m2']['etq'] == ['vacaciones'], 'lo que no es lista o queda vacío se borra')
    check(page.evaluate("separarEtq('Cena  #Vacaciones con #Amigos_2 ')") == {'desc': 'Cena con', 'etq': ['vacaciones', 'amigos_2'], 'n': 2}, 'separar las etiquetas de la descripción')
    check(page.evaluate("separarEtq('Pago C#1 y #')")['desc'] == 'Pago C#1 y #' and page.evaluate("separarEtq('Pago C#1 y #')")['etq'] == [], 'un # pegado a otra palabra o suelto no es etiqueta')
    d = page.evaluate('etqData()')
    g = {o['e']: o for o in d['mes']}
    check(list(g)[0] == 'vacaciones' and g['vacaciones']['t'] == 350000 and g['vacaciones']['n'] == 2 and [c['k'] for c in g['vacaciones']['cats']] == ['hogar', 'comida'], f'del mes: total y categorías cruzadas {g["vacaciones"]}')
    check(abs(g['vacaciones']['pct'] - 350000 / 410000 * 100) < 1e-9 and d['sinEtq'] == 2, '% de lo variable y movimientos sin etiqueta')
    ant = {o['e']: o for o in d['ant']}
    check(set(ant) == {'regalos', 'cumple'} and ant['regalos']['t'] == 20000 and ant['regalos']['meses'] == ['Octubre 2026', 'Septiembre 2026'] and ant['regalos']['n'] == 3, f'meses anteriores sin el mes repetido ni lo roto {d["ant"]}')
    check(page.evaluate('etqConocidas()')[:2] == ['regalos', 'vacaciones'], 'sugerencias: las más usadas primero')
    check(get(page, 'meta')['schemaVersion'] == 5, 'sin cambio de esquema')
    check(not errs, f'sin errores {errs}'); ctx.close()

    for w, hh, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light'), (1280, 900, 'dark')]:
        label = f'etiquetas {w} {theme}'
        print(f'\n== Etiquetas (v4.24) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed, fecha=F)
        page.click('.nav [data-tab=movimientos]'); page.wait_for_selector('#mov-form')
        check(page.locator('#app [data-key=m-m1] .tag.etq').count() == 5 and '#vacaciones' in txt(page, '#app [data-key=m-m2]'), f'{label}: etiquetas en la fila')
        chips = page.evaluate("[...document.querySelectorAll('.etq-chips [data-etq]')].map(b=>b.dataset.etq)")
        check(chips[:1] == ['vacaciones'] and 'regalos' in chips, f'{label}: botones de etiquetas del mes {chips}')
        page.fill('#mov-form [name=desc]', '#solo'); page.fill('#mov-form [name=monto]', '1000'); page.click('#mov-form button.btn'); page.wait_for_timeout(200)
        check(page.get_attribute('#mov-form [name=desc]', 'aria-invalid') == 'true' and 'además de la etiqueta' in txt(page, '#mov-form') and len(get(page, 'current')['movimientos']) == 5, f'{label}: solo etiqueta no guarda')
        page.fill('#mov-form [name=desc]', 'Helado #Vacaciones #postres'); page.fill('#mov-form [name=monto]', '8000'); page.click('#mov-form button.btn'); page.wait_for_timeout(300)
        n = get(page, 'current')['movimientos'][-1]
        check(n['desc'] == 'Helado' and n['etq'] == ['vacaciones', 'postres'] and '#vacaciones #postres' in txt(page, '#toast'), f'{label}: # en la descripción {n}')
        check(get(page, 'meta')['movRec'][0]['d'] == 'Helado', f'{label}: el gasto frecuente se recuerda sin las etiquetas')
        page.click('.etq-chips [data-etq=vacaciones]'); page.wait_for_timeout(200)
        check(sorted(filas(page)) == sorted(['m1', 'm2', n['id']]) and page.input_value('#mov-buscar') == '#vacaciones' and page.get_attribute('.etq-chips [data-etq=vacaciones]', 'aria-pressed') == 'true', f'{label}: tocar la etiqueta filtra {filas(page)}')
        check('3 de 6' in txt(page, '#app .card:has(#mov-buscar) .card-h') and '$ 358.000' in txt(page, '#app .card:has(#mov-buscar) .card-h'), f'{label}: total de la etiqueta')
        no_hscroll(page, w, label)
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en Movimientos {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v424-mov-{w}-{theme}.png'), full_page=True)
        page.click('.etq-chips [data-etq=vacaciones]'); page.wait_for_timeout(200)
        check(len(filas(page)) == 6 and page.input_value('#mov-buscar') == '', f'{label}: tocarla de nuevo saca el filtro')
        page.fill('#mov-buscar', 'regal'); page.dispatch_event('#mov-buscar', 'input'); page.wait_for_timeout(150)
        check(filas(page) == ['m3'], f'{label}: la búsqueda también encuentra etiquetas')
        page.fill('#mov-buscar', ''); page.dispatch_event('#mov-buscar', 'input'); page.wait_for_timeout(150)
        # hoja del movimiento
        page.click('#app [data-key=m-m4] .row-main'); page.wait_for_selector('.sheet #etq-inp')
        check(page.input_value('#etq-inp') == '' and page.locator('.sheet [data-etq-add]').count() >= 3, f'{label}: campo vacío y sugerencias')
        page.click('.sheet [data-etq-add=vacaciones]'); page.wait_for_timeout(100)
        check(page.input_value('#etq-inp') == '#vacaciones' and page.locator('.sheet [data-etq-add=vacaciones]').count() == 0, f'{label}: sugerencia agregada')
        page.fill('#etq-inp', '#a #b #c #d #e #f'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
        check(page.locator('.sheet').count() == 1 and page.get_attribute('#etq-inp', 'aria-invalid') == 'true' and 'Hasta 5' in txt(page, '.sheet'), f'{label}: más de 5 no guarda')
        page.fill('#etq-inp', '#ok #!!'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(200)
        check(page.locator('.sheet').count() == 1 and 'Usá letras' in txt(page, '.sheet'), f'{label}: etiqueta sin letras no guarda')
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en la hoja {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v424-hoja-{w}-{theme}.png'))
        page.fill('#etq-inp', '#Súper, #vacaciones'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        m4 = [m for m in get(page, 'current')['movimientos'] if m['id'] == 'm4'][0]
        check(page.locator('.sheet').count() == 0 and m4.get('etq') == ['super', 'vacaciones'] and 'Etiquetas: #super #vacaciones' in txt(page, '#toast'), f'{label}: guarda con Listo {m4}')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        m4 = [m for m in get(page, 'current')['movimientos'] if m['id'] == 'm4'][0]
        check('etq' not in m4, f'{label}: Deshacer')
        page.click('#app [data-key=m-m2] .row-main'); page.wait_for_selector('.sheet #etq-inp'); page.fill('#etq-inp', ''); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check('etq' not in [m for m in get(page, 'current')['movimientos'] if m['id'] == 'm2'][0] and 'quitadas' in txt(page, '#toast'), f'{label}: vaciar las quita')
        # repetir
        page.click('[data-act=rep-mov][data-id=m3]'); page.wait_for_timeout(300)
        check(get(page, 'current')['movimientos'][-1].get('etq') == ['regalos'], f'{label}: «Repetir» copia las etiquetas')
        # hoja Etiquetas
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run=etiquetas]')
        mi = txt(page, '.sheet [data-run=etiquetas]'); check('Etiquetas' in mi and '#vacaciones' in mi, f'{label}: ítem del menú «{mi}»')
        page.click('.sheet [data-run=etiquetas]'); page.wait_for_selector('.sheet #etq-mes')
        check(page.locator('.sheet [data-etq-g]').count() == 7 and '$ 308.000' in txt(page, '[data-etq-g=vacaciones]') and page.locator('[data-etq-g=vacaciones] [data-etq-cat]').count() == 2, f'{label}: grupos con categorías')
        check(page.locator('#etq-ant tbody tr').count() == 2 and '$ 20.000' in txt(page, '[data-etq-ant=regalos]') and page.locator('#etq-sin').count() == 1, f'{label}: meses anteriores y sin etiqueta')
        sw = page.evaluate("(e=>[e.scrollWidth,e.clientWidth])(document.querySelector('.sheet'))"); check(sw[0] <= sw[1], f'{label}: la hoja entra {sw}')
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en Etiquetas {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v424-etq-{w}-{theme}.png'), full_page=True)
        page.click('[data-etq-ver=regalos]'); page.wait_for_timeout(300)
        check(page.locator('.sheet').count() == 0 and page.evaluate('ui.tab') == 'movimientos' and page.input_value('#mov-buscar') == '#regalos' and len(filas(page)) == 2, f'{label}: «Ver los movimientos» filtra {page.locator(".sheet").count()} {page.evaluate("ui.tab")} {filas(page)}')
        # CSV
        with page.expect_download() as dl: page.evaluate('MENU.csv()')
        csv = pathlib.Path(dl.value.path()).read_text(encoding='utf-8-sig')
        check('"Hotel de prueba #vacaciones #anonuevo #b #c #d"' in csv, f'{label}: el CSV lleva las etiquetas')
        # recarga y cierre
        page.reload(); page.wait_for_selector('.hero')
        check(get(page, 'current')['movimientos'][0]['etq'][0] == 'vacaciones', f'{label}: quedan al recargar')
        if w == 390 and theme == 'light':
            page.click('[data-act=cerrar-mes] >> visible=true'); page.wait_for_selector('.sheet'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
            h0 = get(page, 'history')[0]
            e = h0['detalle'].get('etq', {})
            check(h0['mesLabel'] == 'Noviembre 2026' and e.get('vacaciones', {}).get('t') == 308000 and e['vacaciones']['porCat'] == {'hogar': 300000, 'comida': 8000} and e['regalos']['n'] == 2, f'{label}: el cierre guarda detalle.etq {e}')
            check(get(page, 'current')['movimientos'] == [] and page.evaluate("etqAnteriores()[0].e") == 'vacaciones', f'{label}: mes nuevo vacío y la etiqueta pasa a «Meses anteriores»')
            page.evaluate('MENU.etiquetas()'); page.wait_for_selector('.sheet #etq-ant')
            check(page.locator('#etq-mes-vacio').count() == 1, f'{label}: aviso del mes sin etiquetas')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

    print('\n== Etiquetas (v4.24): sin ninguna')
    s2 = {**seed, 'current': {**seed['current'], 'movimientos': [movs[4]]}, 'history': []}
    ctx, page, errs = new_page(b, 390, 844, seed=s2, fecha=F)
    page.click('.nav [data-tab=movimientos]'); page.wait_for_selector('#mov-form')
    check(page.locator('.etq-chips').count() == 0, 'sin etiquetas no hay botones')
    page.evaluate('MENU.etiquetas()'); page.wait_for_selector('.sheet #etq-vacio'); check(True, 'hoja con explicación cuando no hay')
    check(not errs, f'sin errores {errs}'); ctx.close()


def primera_vez(b):
    print('\n== Primera vez (sin datos)')
    ctx, page, errs = new_page(b, 390, 844, seed={})
    meta = page.evaluate(f"JSON.parse(localStorage.getItem('{P}meta'))")
    check(meta and meta['schemaVersion'] >= 1, 'meta creado en instalación nueva')
    check(page.locator('.appbar .dot').count() == 0, 'sin aviso de novedades la primera vez')
    check(not page.evaluate(f"Object.keys(localStorage).some(k=>k.includes('pre-migracion'))"), 'sin copia pre-migración innecesaria')
    check(page.locator('#aviso-respaldo').count() == 0, 'sin aviso de respaldo en instalación nueva')
    check(not errs, f'sin errores {errs}')
    ctx.close()

def medios(b):
    """(v4.25, ítem 63 primera parte) Medio de pago en los movimientos: campo opcional medio, limpieza, alta con medio, fila con la
    tarjeta, recuadro «Con tarjeta de crédito», búsqueda, hoja del movimiento con Deshacer, «Repetir», cierre (detalle.medios), CSV,
    totales sin cambios; 390/1280 claro/oscuro."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    filas = lambda page: page.evaluate("[...document.querySelectorAll('#app .row[data-key^=m-]')].map(e=>e.dataset.key.slice(2))")
    movs = [{'id': 'm1', 'desc': 'Hotel de prueba', 'monto': 300000, 'categoria': 'hogar', 'fecha': '2026-11-03', 'ts': 1, 'medio': ' Visa-Nacion '},
            {'id': 'm2', 'desc': 'Cena de prueba', 'monto': 50000, 'categoria': 'comida', 'fecha': '2026-11-04', 'ts': 2, 'medio': 'mc-ciudad'},
            {'id': 'm3', 'desc': 'Kiosco de prueba', 'monto': 2000, 'categoria': 'comida', 'fecha': '2026-11-05', 'ts': 3, 'medio': 'efectivo'},
            {'id': 'm4', 'desc': 'Súper de prueba', 'monto': 30000, 'categoria': 'comida', 'fecha': '2026-11-06', 'ts': 4, 'medio': 'bitcoin'},
            {'id': 'm5', 'desc': 'Nafta de prueba', 'monto': 10000, 'categoria': 'transporte', 'fecha': '2026-11-07', 'ts': 5, 'medio': 7},
            {'id': 'm6', 'desc': 'Farmacia de prueba', 'monto': 8000, 'categoria': 'salud', 'fecha': '2026-11-08', 'ts': 6, 'medio': 'toString'}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}], 'gastos': [], 'presupuestos': {}, 'recibos': []},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': movs},
            'history': [], 'meta': {'schemaVersion': 5, 'appVersion': '4.24', 'vistoNovedades': ['4.24'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    print('\n== Medio de pago (v4.25): limpieza y cálculo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    ms = {m['id']: m for m in page.evaluate('current.movimientos')}
    check(ms['m1'].get('medio') == 'visa-nacion' and ms['m2']['medio'] == 'mc-ciudad' and ms['m3']['medio'] == 'efectivo', f"limpieza: minúsculas y sin espacios {ms['m1'].get('medio')}")
    check(all('medio' not in ms[k] for k in ('m4', 'm5', 'm6')), 'lo desconocido, lo que no es texto y las claves heredadas se borran')
    d = page.evaluate('tarjetaDelMes()')
    check(d['t'] == 350000 and d['n'] == 2 and [o['k'] for o in d['por']] == ['visa-nacion', 'mc-ciudad'], f'con tarjeta: total y por tarjeta {d}')
    check(page.evaluate('totals().variables') == 400000, 'los totales no cambian (lo de tarjeta sigue sumando en el mes)')
    check(get(page, 'meta')['schemaVersion'] == 5, 'sin cambio de esquema')
    check(not errs, f'sin errores {errs}'); ctx.close()

    for w, hh, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light'), (1280, 900, 'dark')]:
        label = f'medios {w} {theme}'
        print(f'\n== Medio de pago (v4.25) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed, fecha=F)
        page.click('.nav [data-tab=movimientos]'); page.wait_for_selector('#mov-form')
        check('Visa Nación' in txt(page, '#app [data-key=m-m1] .tag.medio') and page.locator('#app [data-key=m-m1] .tag.medio svg').count() == 1, f'{label}: la tarjeta en la fila')
        check('Efectivo' in txt(page, '#app [data-key=m-m3] .tag.medio') and page.locator('#app [data-key=m-m4] .tag.medio').count() == 0, f'{label}: contado sin ícono; sin medio, sin etiqueta')
        box = txt(page, '#mov-tarj')
        check('$ 350.000' in box and '2 gastos' in box and 'Visa Nación: $ 300.000' in box and 'Mastercard Ciudad: $ 50.000' in box, f'{label}: recuadro con tarjeta {box}')
        page.fill('#mov-form [name=desc]', 'Zapatillas de prueba'); page.fill('#mov-form [name=monto]', '90000'); page.select_option('#mov-form [name=medio]', 'mc-nacion')
        page.click('#mov-form button.btn'); page.wait_for_timeout(300)
        n = get(page, 'current')['movimientos'][-1]
        check(n['desc'] == 'Zapatillas de prueba' and n['medio'] == 'mc-nacion' and 'Mastercard Nación' in txt(page, '#toast'), f'{label}: alta con medio {n}')
        check(page.input_value('#mov-form [name=medio]') == '', f'{label}: el formulario vuelve a «Sin indicar»')
        check('$ 440.000' in txt(page, '#mov-tarj') and 'Mastercard Nación: $ 90.000' in txt(page, '#mov-tarj'), f'{label}: el recuadro se actualiza')
        page.fill('#mov-form [name=desc]', 'Pan de prueba'); page.fill('#mov-form [name=monto]', '1500'); page.click('#mov-form button.btn'); page.wait_for_timeout(300)
        check('medio' not in get(page, 'current')['movimientos'][-1], f'{label}: sin indicar no guarda el campo')
        no_hscroll(page, w, label)
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en Movimientos {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v425-mov-{w}-{theme}.png'), full_page=True)
        page.fill('#mov-buscar', 'visa'); page.dispatch_event('#mov-buscar', 'input'); page.wait_for_timeout(150)
        check(filas(page) == ['m1'], f'{label}: buscar «visa» {filas(page)}')
        page.fill('#mov-buscar', 'tarjeta'); page.dispatch_event('#mov-buscar', 'input'); page.wait_for_timeout(150)
        check(sorted(filas(page)) == sorted(['m1', 'm2', n['id']]), f'{label}: buscar «tarjeta» {filas(page)}')
        page.fill('#mov-buscar', ''); page.dispatch_event('#mov-buscar', 'input'); page.wait_for_timeout(150)
        # hoja del movimiento
        page.click('#app [data-key=m-m4] .row-main'); page.wait_for_selector('.sheet #medio-inp')
        check(page.input_value('#medio-inp') == '', f'{label}: hoja sin medio')
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en la hoja {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v425-hoja-{w}-{theme}.png'))
        page.select_option('#medio-inp', 'visa-ciudad'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        m4 = [m for m in get(page, 'current')['movimientos'] if m['id'] == 'm4'][0]
        check(page.locator('.sheet').count() == 0 and m4.get('medio') == 'visa-ciudad' and 'Medio de pago: Visa Ciudad' in txt(page, '#toast'), f'{label}: guarda con Listo {m4}')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        m4 = [m for m in get(page, 'current')['movimientos'] if m['id'] == 'm4'][0]
        check('medio' not in m4, f'{label}: Deshacer lo saca {m4}')
        page.click('#app [data-key=m-m1] .row-main'); page.wait_for_selector('.sheet #medio-inp')
        check(page.input_value('#medio-inp') == 'visa-nacion', f'{label}: la hoja muestra el medio')
        page.fill('#etq-inp', '#viaje'); page.select_option('#medio-inp', ''); page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        m1 = [m for m in get(page, 'current')['movimientos'] if m['id'] == 'm1'][0]
        check('medio' not in m1 and m1.get('etq') == ['viaje'] and 'Medio de pago quitado · Etiquetas: #viaje' in txt(page, '#toast'), f'{label}: medio y etiquetas juntos {m1}')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        m1 = [m for m in get(page, 'current')['movimientos'] if m['id'] == 'm1'][0]
        check(m1.get('medio') == 'visa-nacion' and 'etq' not in m1, f'{label}: Deshacer vuelve las dos cosas {m1}')
        # repetir
        page.click('#app [data-key=m-m2] [data-act=rep-mov]'); page.wait_for_timeout(300)
        r = get(page, 'current')['movimientos'][-1]
        check(r['desc'] == 'Cena de prueba' and r.get('medio') == 'mc-ciudad', f'{label}: «Repetir» copia el medio {r}')
        page.reload(); page.wait_for_selector('.hero')
        check(page.evaluate("current.movimientos.find(m=>m.id==='m1').medio") == 'visa-nacion', f'{label}: queda guardado al recargar')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

    print('\n== Medio de pago (v4.25): CSV y cierre')
    ctx, page, errs = new_page(b, 1280, 900, seed=seed, fecha=F)
    with page.expect_download() as dl: page.evaluate('MENU.csv()')
    csv = pathlib.Path(dl.value.path()).read_text(encoding='utf-8-sig')
    check('"Hotel de prueba (Visa Nación)"' in csv and '"Súper de prueba"' in csv, 'el CSV lleva el medio entre paréntesis')
    det = page.evaluate("mediosDelMes()")
    check(det == {'visa-nacion': {'t': 300000, 'n': 1}, 'mc-ciudad': {'t': 50000, 'n': 1}, 'efectivo': {'t': 2000, 'n': 1}}, f'para el cierre: {det}')
    page.click('[data-act=cerrar-mes] >> visible=true'); page.wait_for_selector('.sheet'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
    h0 = get(page, 'history')[0]
    check(h0['mesLabel'] == 'Noviembre 2026' and h0['detalle'].get('medios') == det and h0['gastos'] == 400000, f"el cierre guarda detalle.medios y el total no cambia {h0['detalle'].get('medios')} {h0['gastos']}")
    page.click('.nav [data-tab=movimientos]'); page.wait_for_selector('#mov-form')
    check(page.locator('#mov-tarj').count() == 0, 'mes nuevo sin recuadro de tarjeta')
    check(not errs, f'sin errores {errs}'); ctx.close()

def tarjres(b):
    """(v4.26, ítem 63 segunda parte) «Lo de tarjeta va al resumen»: config.tarjResumen opcional, totales sin lo de tarjeta, ámbitos,
    top, fila, recuadro, interruptor con Deshacer, recarga, cierre (detalle.tarjAparte), Historial; 390/1280 claro/oscuro."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    movs = [{'id': 'm1', 'desc': 'Hotel de prueba', 'monto': 300000, 'categoria': 'hogar', 'fecha': '2026-11-03', 'ts': 1, 'medio': 'visa-nacion'},
            {'id': 'm2', 'desc': 'Cena de prueba', 'monto': 50000, 'categoria': 'comida', 'fecha': '2026-11-04', 'ts': 2, 'medio': 'mc-ciudad'},
            {'id': 'm3', 'desc': 'Kiosco de prueba', 'monto': 2000, 'categoria': 'comida', 'fecha': '2026-11-05', 'ts': 3, 'medio': 'efectivo'},
            {'id': 'm4', 'desc': 'Insumos de prueba', 'monto': 40000, 'categoria': 'consultorio', 'fecha': '2026-11-06', 'ts': 4, 'medio': 'tarjeta'},
            {'id': 'm5', 'desc': 'Súper de prueba', 'monto': 30000, 'categoria': 'comida', 'fecha': '2026-11-07', 'ts': 5}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}],
                       'gastos': [{'id': 'g1', 'nombre': 'Visa Banco Nación', 'estimado': 500000, 'categoria': 'tarjeta', 'vence': 5, 'nota': ''}], 'presupuestos': {}, 'recibos': []},
            'current': {'mesLabel': 'Noviembre 2026', 'gastos': {'g1': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': movs},
            'history': [], 'meta': {'schemaVersion': 5, 'appVersion': '4.25', 'vistoNovedades': ['4.25'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1795000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-11-15T10:00:00'
    print('\n== Lo de tarjeta va al resumen (v4.26): cálculo')
    s2 = json.loads(json.dumps(seed)); s2['config']['tarjResumen'] = 'si'
    ctx, page, errs = new_page(b, 390, 844, seed=s2, fecha=F)
    check(page.evaluate("config.tarjResumen") is None and page.evaluate('totals().variables') == 422000, 'valor raro → apagado, los totales como antes')
    check(page.evaluate('totals().tarjAparte') == 0 and page.locator('#app [data-act=ir][data-f=movimientos] small').inner_text() == 'acumulado', 'apagado: nada aparte')
    page.evaluate("config.tarjResumen=true")
    t = page.evaluate('totals()')
    check(t['variables'] == 32000 and t['tarjAparte'] == 390000 and t['nTarjAparte'] == 3, f"encendido: variables sin tarjeta {t['variables']} {t['tarjAparte']}")
    check(t['gastos'] == 532000 and t['ahorro'] == 368000 and 'consultorio' not in t['porCat'] and t['porCat'].get('hogar') is None, f"gastos, ahorro y por categoría {t['gastos']} {t['porCat']}")
    a = page.evaluate('ambData()')
    check(a['hogar']['variables'] + a['cons']['variables'] == 32000 and a['cons']['variables'] == 0, f'ámbitos sin lo de tarjeta {a["cons"]["variables"]}')
    top = page.evaluate('topGastos(totals()).map(o=>o.k)')
    check('m-m1' not in top and 'g-g1' in top, f'top sin lo de tarjeta {top}')
    check(page.evaluate('tarjAparteDetalle()') == {'t': 390000, 'n': 3, 'por': {'visa-nacion': 300000, 'mc-ciudad': 50000, 'tarjeta': 40000}}, 'detalle para el cierre')
    check(get(page, 'meta')['schemaVersion'] == 5, 'sin cambio de esquema')
    check(not errs, f'sin errores {errs}'); ctx.close()

    for w, hh, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light'), (1280, 900, 'dark')]:
        label = f'tarjres {w} {theme}'
        print(f'\n== Lo de tarjeta va al resumen (v4.26) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed, fecha=F)
        page.click('.nav [data-tab=movimientos]'); page.wait_for_selector('#mov-tarj')
        sw = page.locator('#mov-tarj [data-act=tarj-resumen]')
        check(sw.get_attribute('aria-checked') == 'false' and 'activá' in txt(page, '#mov-tarj'), f'{label}: interruptor apagado con explicación')
        check(page.locator('#app .tag.tarj-res').count() == 0, f'{label}: sin marcas mientras está apagado')
        sw.click(); page.wait_for_timeout(300)
        check(get(page, 'config').get('tarjResumen') is True and sw.get_attribute('aria-checked') == 'true', f'{label}: se enciende y se guarda')
        check('No suman en Noviembre 2026' in txt(page, '#mov-tarj') and 'va al resumen' in txt(page, '#toast'), f'{label}: texto y aviso')
        check(page.locator('#app [data-key=m-m1] .tag.tarj-res').count() == 1 and page.locator('#app [data-key=m-m3] .tag.tarj-res').count() == 0 and page.locator('#app [data-key=m-m5] .tag.tarj-res').count() == 0, f'{label}: «Va al resumen» solo en lo de tarjeta')
        check(page.locator('#app [data-key=m-m1] .amt.aparte').count() == 1, f'{label}: monto tachado')
        sub = txt(page, '#app .card-h .sub >> nth=0') if False else page.evaluate("[...document.querySelectorAll('#app .card-h .sub')].map(e=>e.innerText.replace(/\\u00a0/g,' ')).join('|')")
        check('$ 32.000 + $ 390.000 al resumen' in sub, f'{label}: encabezado {sub}')
        check(page.evaluate('document.activeElement?.dataset?.act') == 'tarj-resumen', f'{label}: el foco queda en el interruptor')
        no_hscroll(page, w, label)
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v426-mov-{w}-{theme}.png'), full_page=True)
        page.click('.nav [data-tab=resumen]'); page.wait_for_selector('.hero')
        check(page.locator('#app [data-act=ir][data-f=movimientos] small').inner_text() == 'sin lo de tarjeta', f'{label}: el Resumen lo aclara')
        page.click('.nav [data-tab=movimientos]'); page.wait_for_selector('#mov-tarj')
        page.click('#mov-tarj [data-act=tarj-resumen]'); page.wait_for_timeout(300)
        check('tarjResumen' not in get(page, 'config') and page.evaluate('totals().variables') == 422000, f'{label}: se apaga y vuelve a sumar')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check(get(page, 'config').get('tarjResumen') is True, f'{label}: Deshacer lo vuelve a encender')
        page.reload(); page.wait_for_selector('.hero')
        check(page.evaluate('totals().tarjAparte') == 390000, f'{label}: queda al recargar')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

    print('\n== Lo de tarjeta va al resumen (v4.26): cierre e Historial')
    s3 = json.loads(json.dumps(seed)); s3['config']['tarjResumen'] = True
    ctx, page, errs = new_page(b, 1280, 900, seed=s3, fecha=F)
    page.click('[data-act=cerrar-mes] >> visible=true'); page.wait_for_selector('.sheet #cierre-tarj')
    c = txt(page, '#cierre-tarj')
    check('$ 390.000' in c and 'Visa Nación, Mastercard Ciudad y Otra tarjeta' in c, f'la hoja de cierre lo dice {c}')
    page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'contraste AA en el cierre {malos[:3]}')
    page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
    h0 = get(page, 'history')[0]
    check(h0['gastos'] == 532000 and h0['detalle']['variables'] == 32000 and h0['detalle']['tarjAparte']['t'] == 390000, f"cierre: totales sin tarjeta y detalle {h0['gastos']} {h0['detalle'].get('tarjAparte')}")
    check(h0['detalle']['medios']['visa-nacion']['t'] == 300000, 'detalle.medios sigue completo')
    check(get(page, 'config').get('tarjResumen') is True, 'el interruptor sigue para el mes nuevo')
    page.click('.nav [data-tab=historial]'); page.click('#app [data-act=hist-toggle][data-i="0"]'); page.wait_for_selector('.tarj-hist')
    check('ya incluido en el resumen: $ 390.000' in txt(page, '.tarj-hist') and 'Visa Nación $ 300.000' in txt(page, '.tarj-hist'), 'el Historial lo muestra')
    check(not errs, f'sin errores {errs}'); ctx.close()

def tarjfechas(b):
    """(v4.27, ítem 64) Cierre y vencimiento de cada tarjeta: config.tarjFechas opcional (limpieza), sugerencia del resumen
    (campos prox* o texto de la fuente), hoja con errores, Usar lo del resumen, Guardar/Deshacer, estados, Movimientos, menú,
    datos viejos intactos; 390/1280 claro/oscuro."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    movs = [{'id': 'm1', 'desc': 'Hotel de prueba', 'monto': 300000, 'categoria': 'hogar', 'fecha': '2026-12-03', 'ts': 1, 'medio': 'visa-nacion'},
            {'id': 'm2', 'desc': 'Cena de prueba', 'monto': 50000, 'categoria': 'comida', 'fecha': '2026-12-04', 'ts': 2, 'medio': 'mc-nacion'}]
    docs = [{'id': '2027-01-visa-nacion', 'mes': '2027-01', 'clave': 'visa-nacion', 'concepto': 'Visa Banco Nación', 'cuenta': 'Banco Nación', 'pesos': 100000, 'usd': 10, 'percepcion': 3000, 'vence': '2027-01-05',
             'fuente': 'Resumen de prueba. Próximo cierre 21/01/2027, próximo vencimiento 03/02/2027.'},
            {'id': '2026-12-visa-nacion', 'mes': '2026-12', 'clave': 'visa-nacion', 'pesos': 1, 'usd': 0, 'percepcion': 0, 'vence': '2026-12-02', 'fuente': 'Próximo cierre 23/12/2026'},
            {'id': '2027-01-mc-nacion', 'mes': '2027-01', 'clave': 'mc-nacion', 'pesos': 80000, 'usd': 0, 'percepcion': 0, 'vence': '2027-01-06', 'proxCierre': '2027-01-22', 'proxVence': '2027-02-04', 'fuente': 'sin fechas'},
            {'id': '2027-01-expensas', 'mes': '2027-01', 'clave': 'expensas', 'pesos': 5, 'usd': 0, 'percepcion': 0, 'vence': '2027-01-10', 'fuente': ''}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}],
                       'gastos': [{'id': 'g1', 'nombre': 'Visa Banco Nación', 'estimado': 500000, 'categoria': 'tarjeta', 'vence': 5, 'nota': ''}], 'presupuestos': {}, 'recibos': []},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {'g1': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': movs},
            'history': [], 'docs': docs,
            'meta': {'schemaVersion': 5, 'appVersion': '4.26', 'vistoNovedades': ['4.26'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1798000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-12-30T10:00:00'
    print('\n== Cierre y vencimiento de tarjetas (v4.27): cálculo y limpieza')
    s2 = json.loads(json.dumps(seed))
    s2['config']['tarjFechas'] = {'visa-nacion': {'cierre': '2027-01-21', 'vence': '2027-01-02'}, 'mc-nacion': {'cierre': 'mañana', 'vence': '2027-02-04'},
                                  'toString': {'cierre': '2027-01-01'}, 'tarjeta': {'cierre': '2027-01-01'}, 'visa-ciudad': 'x'}
    ctx, page, errs = new_page(b, 390, 844, seed=s2, fecha=F)
    tf = page.evaluate('config.tarjFechas')
    check(tf == {'visa-nacion': {'cierre': '2027-01-21'}, 'mc-nacion': {'vence': '2027-02-04'}}, f'limpieza: claves desconocidas, fecha inválida y vencimiento antes del cierre {tf}')
    page.evaluate("config.tarjFechas='nada'; limpiarTarjFechas(config)")
    check(page.evaluate("config.tarjFechas") is None, 'valor que no es objeto → se borra')
    sug = page.evaluate("tarjDocSug('visa-nacion')")
    check(sug == {'mes': '2027-01', 'vence': '2027-01-05', 'pesos': 97000, 'prox': {'cierre': '2027-01-21', 'vence': '2027-02-03'}}, f'sugerencia del texto de la fuente (el resumen más nuevo) {sug}')
    sug = page.evaluate("tarjDocSug('mc-nacion')")
    check(sug['prox'] == {'cierre': '2027-01-22', 'vence': '2027-02-04'}, f'sugerencia de proxCierre/proxVence {sug}')
    check(page.evaluate("tarjDocSug('mc-ciudad')") is None, 'sin resumen: sin sugerencia')
    check(page.evaluate("tfFuente('PROXIMO CIERRE: 5/1/2027','cierre')") == '2027-01-05' and page.evaluate("tfFuente('Próximo cierre 31/02/2027','cierre')") == '', 'lee la fecha del texto y rechaza fechas imposibles')
    page.evaluate("config.tarjFechas={'visa-nacion':{cierre:'2027-01-21',vence:'2027-02-03'},'mc-nacion':{cierre:'2026-12-30'},'mc-ciudad':{cierre:'2026-12-20',vence:'2027-01-08'},'visa-ciudad':{vence:'2026-12-10'}}")
    e = page.evaluate("TARJ_FECHAS.map(k=>tarjFechaEstado(k))")
    check(e[1] == {'cls': 'ok', 'txt': 'Cierra en 22 días (21/01) · vence el 03/02'}, f'estado con días que faltan {e[1]}')
    check(e[0]['cls'] == 'hoy' and e[0]['txt'].startswith('Cierra hoy'), f'cierra hoy {e[0]}')
    check(e[2]['cls'] == 'paso' and 'Cerró el 20/12' in e[2]['txt'] and 'vence en 9 días (08/01)' in e[2]['txt'] and 'cargá el próximo' in e[2]['txt'], f'ya cerró {e[2]}')
    check(e[3]['cls'] == 'paso' and 'Venció el 10/12' in e[3]['txt'], f'solo vencimiento pasado {e[3]}')
    check(get(page, 'meta')['schemaVersion'] == 5, 'sin cambio de esquema')
    check(not errs, f'sin errores {errs}'); ctx.close()

    for w, hh, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light'), (1280, 900, 'dark')]:
        label = f'tarjfechas {w} {theme}'
        print(f'\n== Cierre y vencimiento de tarjetas (v4.27) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed, fecha=F)
        page.click('.nav [data-tab=movimientos]'); page.wait_for_selector('#mov-tarj')
        check('Anotar cierre y vencimiento' in txt(page, '#mov-tarj [data-act=tarj-fechas]'), f'{label}: enlace en el recuadro de tarjetas')
        page.click('#mov-tarj [data-act=tarj-fechas]'); page.wait_for_selector('.sheet #tf-lista')
        check(page.locator('.sheet fieldset.tf-g').count() == 4, f'{label}: las 4 tarjetas')
        check('Sin fechas cargadas' in txt(page, '#tf-est-visa-nacion'), f'{label}: sin fechas al principio')
        check('Resumen actual: vence el 05/01 · $ 97.000' in txt(page, '[data-tf-doc=visa-nacion]'), f'{label}: resumen actual con lo que hay que pagar')
        check(page.locator('[data-tf-doc=mc-ciudad]').count() == 0, f'{label}: sin resumen no muestra nada')
        u = page.locator('[data-tf-usar=visa-nacion]')
        check(u.count() == 1 and 'cierra 21/01, vence 03/02' in txt(page, '[data-tf-usar=visa-nacion]'), f'{label}: «Usar lo del resumen»')
        no_hscroll(page, w, label)
        page.wait_for_timeout(350); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v427-hoja-{w}-{theme}.png'), full_page=True)
        u.click()
        check(page.input_value('[name=c_visa-nacion]') == '2027-01-21' and page.input_value('[name=v_visa-nacion]') == '2027-02-03' and not u.is_visible(), f'{label}: lo copia al formulario')
        check('tarjFechas' not in get(page, 'config'), f'{label}: todavía no se guarda')
        page.fill('[name=c_mc-ciudad]', '2027-01-20'); page.fill('[name=v_mc-ciudad]', '2027-01-10')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check(page.locator('.sheet [name=v_mc-ciudad][aria-invalid=true]').count() == 1 and 'después del cierre' in txt(page, '.sheet'), f'{label}: error si vence antes del cierre')
        check('tarjFechas' not in get(page, 'config'), f'{label}: con error no guarda')
        page.fill('[name=v_mc-ciudad]', '2027-02-02')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
        tf = get(page, 'config').get('tarjFechas')
        check(tf == {'visa-nacion': {'cierre': '2027-01-21', 'vence': '2027-02-03'}, 'mc-ciudad': {'cierre': '2027-01-20', 'vence': '2027-02-02'}}, f'{label}: guarda {tf}')
        check('guardadas' in txt(page, '#toast'), f'{label}: aviso')
        li = txt(page, '#mov-tarj li[data-medio=visa-nacion]')
        check('cierra 21/01' in li and txt(page, '#mov-tarj li[data-medio=mc-nacion]').count('cierra') == 0, f'{label}: Movimientos muestra el cierre {li}')
        check('Cierre y vencimiento de cada tarjeta' == txt(page, '#mov-tarj [data-act=tarj-fechas]'), f'{label}: el enlace cambia')
        no_hscroll(page, w, label + ' movimientos')
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en Movimientos {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v427-mov-{w}-{theme}.png'), full_page=True)
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check('tarjFechas' not in get(page, 'config'), f'{label}: Deshacer las borra')
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run=tarjfechas]')
        check('Cuándo cierra y vence' in txt(page, '.sheet [data-run=tarjfechas]'), f'{label}: opción en el menú')
        page.click('.sheet [data-run=tarjfechas]'); page.wait_for_selector('.sheet #tf-lista')
        page.click('[data-tf-usar=mc-nacion]'); page.click('.sheet button[type=submit]'); page.wait_for_timeout(400)
        page.reload(); page.wait_for_selector('.hero')
        check(page.evaluate('config.tarjFechas') == {'mc-nacion': {'cierre': '2027-01-22', 'vence': '2027-02-04'}}, f'{label}: queda al recargar')
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run=tarjfechas]')
        check('Mastercard Nación: cierra en 23 días' in txt(page, '.sheet [data-run=tarjfechas]'), f'{label}: el menú resume {txt(page, ".sheet [data-run=tarjfechas]")}')
        check(page.evaluate('current.movimientos.length') == 2 and page.evaluate('totals().variables') == 350000, f'{label}: movimientos y totales intactos')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def cuotas(b):
    """(v4.28, ítem 65) Compras en cuotas: config.cuotas opcional (limpieza), cálculo contra el mes abierto (cuota actual, faltan,
    termina), hoja con lista, totales, terminadas, alta con errores, edición, eliminar, Deshacer, Movimientos, menú, recarga,
    totales del mes intactos; 390/1280 claro/oscuro."""
    get = lambda page, k: page.evaluate(f"JSON.parse(localStorage.getItem('{P}{k}'))")
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    movs = [{'id': 'm1', 'desc': 'Cena de prueba', 'monto': 50000, 'categoria': 'comida', 'fecha': '2026-12-04', 'ts': 1, 'medio': 'mc-nacion'}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}],
                       'gastos': [{'id': 'g1', 'nombre': 'Visa Banco Nación', 'estimado': 500000, 'categoria': 'tarjeta', 'vence': 5, 'nota': ''}], 'presupuestos': {}, 'recibos': []},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {'g1': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': movs},
            'history': [],
            'meta': {'schemaVersion': 5, 'appVersion': '4.27', 'vistoNovedades': ['4.27'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1798000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-12-31T10:00:00'
    print('\n== Compras en cuotas (v4.28): cálculo y limpieza')
    s2 = json.loads(json.dumps(seed))
    s2['config']['cuotas'] = [{'id': 'a', 'desc': ' Heladera ', 'monto': 100000, 'n': 6, 'desde': '2026-10', 'medio': 'visa-nacion'},
                              {'id': 'a', 'desc': 'Tele', 'monto': 50000.555, 'n': 3, 'desde': '2026-12', 'medio': 'toString'},
                              {'id': 'c', 'desc': '', 'monto': 1, 'n': 3, 'desde': '2026-12'}, {'id': 'd', 'desc': 'x', 'monto': 0, 'n': 3, 'desde': '2026-12'},
                              {'id': 'e', 'desc': 'x', 'monto': 1, 'n': 1, 'desde': '2026-12'}, {'id': 'f', 'desc': 'x', 'monto': 1, 'n': 3, 'desde': '2026-13'}, 'nada']
    ctx, page, errs = new_page(b, 390, 844, seed=s2, fecha=F)
    q = page.evaluate('config.cuotas')
    check(len(q) == 2 and q[0] == {'id': 'a', 'desc': 'Heladera', 'monto': 100000, 'n': 6, 'desde': '2026-10', 'medio': 'visa-nacion'}
          and q[1]['id'] != 'a' and q[1]['monto'] == 50000.56 and 'medio' not in q[1], f'limpieza: vacías, montos, cantidad, mes inválido, id repetido, medio raro {q}')
    page.evaluate("config.cuotas='x'; limpiarCuotas(config)")
    check(page.evaluate('config.cuotas') is None, 'valor que no es lista → se borra')
    check(page.evaluate("[cuoMes('2026-12',1), cuoMes('2026-01',-1), cuoMes('2026-10',5), cuoEntre('2026-10','2027-01')]") == ['2027-01', '2025-12', '2027-03', 3], 'aritmética de meses')
    f = page.evaluate("cuoInfo({desc:'H',monto:100000,n:6,desde:'2026-10'})")
    check(f == {'i': 3, 'est': 'act', 'pag': 3, 'faltan': 3, 'falta': 300000, 'total': 600000, 'fin': '2027-03', 'activa': True}, f'cuota 3 de 6 en diciembre {f}')
    t = page.evaluate("cuoTxt({desc:'H',monto:100000,n:6,desde:'2026-10'})").replace('\xa0', ' ')
    check(t == 'Cuota 3 de 6 · faltan 3 ($ 300.000) · termina en marzo 2027', f'texto {t}')
    e = page.evaluate("[cuoInfo({monto:1,n:3,desde:'2026-10'}).est, cuoInfo({monto:1,n:3,desde:'2026-09'}).est, cuoInfo({monto:1,n:3,desde:'2027-02'}).est, cuoInfo({monto:1,n:3,desde:'2027-02'}).falta]")
    check(e == ['fin', 'term', 'fut', 3], f'última, terminada, futura (falta todo) {e}')
    page.evaluate("config.cuotas=[{id:'a',desc:'A',monto:100000,n:6,desde:'2026-10'},{id:'b',desc:'B',monto:20000,n:3,desde:'2026-10'},{id:'c',desc:'C',monto:5000,n:2,desde:'2026-01'},{id:'d',desc:'D',monto:1000,n:4,desde:'2027-03'}]")
    d = page.evaluate("(d=>({mes:d.mes, falta:d.falta, act:d.act.map(o=>o.q.id), fut:d.fut.map(o=>o.q.id), term:d.term.map(o=>o.q.id)}))(cuotasData())")
    check(d == {'mes': 120000, 'falta': 304000, 'act': ['b', 'a'], 'fut': ['d'], 'term': ['c']}, f'totales: este mes, falta (con futuras), orden por fin {d}')
    check(page.evaluate('totals().variables') == 50000, 'no suma a los gastos del mes')
    check(get(page, 'meta')['schemaVersion'] == 5, 'sin cambio de esquema')
    check(not errs, f'sin errores {errs}'); ctx.close()

    for w, hh, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light'), (1280, 900, 'dark')]:
        label = f'cuotas {w} {theme}'
        print(f'\n== Compras en cuotas (v4.28) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed, fecha=F)
        page.click('.nav [data-tab=movimientos]'); page.wait_for_selector('#mov-tarj')
        check(page.locator('#mov-cuo').count() == 0 and page.locator('#mov-tarj [data-act=cuotas]').count() == 1, f'{label}: sin cuotas, enlace en el recuadro de tarjetas')
        page.click('#mov-tarj [data-act=cuotas]'); page.wait_for_selector('.sheet #cuo-vacio')
        page.click('.sheet button[type=submit]'); page.wait_for_selector('.sheet [name=desc]')
        check(page.input_value('.sheet [name=actual]') == '1' and 'Cuota de diciembre 2026' in txt(page, '.sheet'), f'{label}: formulario nuevo con cuota 1 de diciembre')
        page.fill('.sheet [name=actual]', '')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        bad = page.evaluate("[...document.querySelectorAll('.sheet [aria-invalid=true]')].map(x=>x.name).sort()")
        check(bad == ['actual', 'desc', 'monto', 'n'], f'{label}: errores en línea {bad}')
        check('cuotas' not in get(page, 'config'), f'{label}: con error no guarda')
        page.fill('.sheet [name=desc]', 'Heladera'); page.fill('.sheet [name=monto]', '100.000'); page.fill('.sheet [name=n]', '6'); page.fill('.sheet [name=actual]', '9')
        page.click('.sheet button[type=submit]'); page.wait_for_timeout(300)
        check('No puede ser más que 6' in txt(page, '.sheet'), f'{label}: la cuota no puede pasar la cantidad')
        page.fill('.sheet [name=actual]', '3'); page.select_option('.sheet [name=medio]', 'visa-nacion')
        page.screenshot(path=str(SHOTS / f'v428-form-{w}-{theme}.png'), full_page=True)
        page.click('.sheet button[type=submit]'); page.wait_for_selector('.sheet #cuo-tot')
        q = get(page, 'config').get('cuotas')
        check(q and len(q) == 1 and {k: q[0][k] for k in ('desc', 'monto', 'n', 'desde', 'medio')} == {'desc': 'Heladera', 'monto': 100000, 'n': 6, 'desde': '2026-10', 'medio': 'visa-nacion'}, f'{label}: guarda con la primera cuota en octubre {q}')
        check('Heladera en 6 cuotas' in txt(page, '#toast'), f'{label}: aviso')
        row = txt(page, '.sheet [data-cuo]')
        check('Cuota 3 de 6' in row and 'faltan 3 ($ 300.000)' in row and 'termina en marzo 2027' in row and 'Visa Nación' in row and 'total $ 600.000' in row, f'{label}: fila {row}')
        tot = txt(page, '#cuo-tot')
        check('$ 100.000' in tot and '$ 300.000' in tot, f'{label}: totales {tot}')
        # segunda compra, futura no; una que termina este mes
        page.click('.sheet button[type=submit]'); page.wait_for_selector('.sheet [name=desc]')
        page.fill('.sheet [name=desc]', 'Zapatillas'); page.fill('.sheet [name=monto]', '20000'); page.fill('.sheet [name=n]', '3'); page.fill('.sheet [name=actual]', '3')
        page.click('.sheet button[type=submit]'); page.wait_for_selector('.sheet #cuo-tot')
        check(page.locator('.sheet #cuo-lista [data-cuo]').count() == 2 and 'es la última' in txt(page, '#cuo-lista'), f'{label}: la que termina este mes')
        no_hscroll(page, w, label)
        page.wait_for_timeout(350); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v428-lista-{w}-{theme}.png'), full_page=True)
        # editar la heladera: cuota 4
        page.locator('.sheet [data-cuo]', has_text='Heladera').click(); page.wait_for_selector('.sheet [name=desc]')
        check(page.input_value('.sheet [name=actual]') == '3' and page.input_value('.sheet [name=n]') == '6' and 'Cuota 3 de 6' in txt(page, '#cuo-info'), f'{label}: edición precargada')
        page.fill('.sheet [name=actual]', '4'); page.click('.sheet button[type=submit]'); page.wait_for_selector('.sheet #cuo-tot')
        h = [x for x in get(page, 'config')['cuotas'] if x['desc'] == 'Heladera'][0]
        check(h['desde'] == '2026-09' and 'guardada' in txt(page, '#toast'), f'{label}: edición mueve la primera cuota {h}')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        h = [x for x in get(page, 'config')['cuotas'] if x['desc'] == 'Heladera'][0]
        check(h['desde'] == '2026-10' and 'Cuota 3 de 6' in txt(page, '.sheet #cuo-lista'), f'{label}: Deshacer la edición y la lista se actualiza')
        # eliminar zapatillas
        page.locator('.sheet [data-cuo]', has_text='Zapatillas').click(); page.wait_for_selector('.sheet [name=desc]')
        page.click('.sheet .actions .danger'); page.wait_for_selector('.sheet #cuo-tot')
        check(len(get(page, 'config')['cuotas']) == 1 and 'Se eliminó' in txt(page, '#toast'), f'{label}: eliminar')
        page.click('#toast-undo'); page.wait_for_timeout(300)
        check(len(get(page, 'config')['cuotas']) == 2, f'{label}: Deshacer el borrado')
        page.click('.sheet .actions .ghost'); page.wait_for_timeout(300)
        mc = txt(page, '#mov-cuo')
        check('En cuotas este mes: $ 120.000 (2 compras)' in mc and 'falta $ 300.000' in mc, f'{label}: Movimientos muestra las cuotas {mc}')
        check(page.locator('#mov-tarj [data-act=cuotas]').count() == 0, f'{label}: el enlace del recuadro se va')
        check(page.evaluate('totals().variables') == 50000, f'{label}: no cambia los gastos del mes')
        no_hscroll(page, w, label + ' movimientos')
        page.wait_for_timeout(300); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA en Movimientos {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v428-mov-{w}-{theme}.png'), full_page=True)
        page.reload(); page.wait_for_selector('.hero')
        check(len(page.evaluate('config.cuotas')) == 2, f'{label}: queda al recargar')
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run=cuotas]')
        mt = txt(page, '.sheet [data-run=cuotas]')
        check('Este mes $ 120.000 · falta $ 300.000' in mt, f'{label}: el menú resume {mt}')
        page.click('.sheet [data-run=cuotas]'); page.wait_for_selector('.sheet #cuo-tot')
        check(page.locator('.sheet #cuo-lista [data-cuo]').count() == 2, f'{label}: se abre desde el menú')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def cuotas_proy(b):
    """(v4.29, ítem 66) Proyección de cuotas de los próximos 6 meses: cálculo (total, promedio, baja, libre, después,
    termina/empieza), sin cuotas, no suma a los gastos, hoja en 390/1280 claro/oscuro con contraste y sin scroll lateral."""
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    cu = [{'id': 'a', 'desc': 'Heladera', 'monto': 100000, 'n': 6, 'desde': '2026-10'}, {'id': 'b', 'desc': 'Zapatillas', 'monto': 20000, 'n': 3, 'desde': '2026-10'},
          {'id': 'c', 'desc': 'Vieja', 'monto': 5000, 'n': 2, 'desde': '2026-01'}, {'id': 'd', 'desc': 'Auriculares', 'monto': 1000, 'n': 4, 'desde': '2027-03'}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}],
                       'gastos': [{'id': 'g1', 'nombre': 'Visa Banco Nación', 'estimado': 500000, 'categoria': 'tarjeta', 'vence': 5, 'nota': ''}], 'presupuestos': {}, 'recibos': [], 'cuotas': cu},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {'g1': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': []},
            'history': [],
            'meta': {'schemaVersion': 5, 'appVersion': '4.28', 'vistoNovedades': ['4.28'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1798000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-12-31T10:00:00'
    print('\n== Cuotas próximos 6 meses (v4.29): cálculo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    p = page.evaluate("(p=>({t:p.meses.map(m=>m.t), mk:p.meses.map(m=>m.mk), n:p.meses.map(m=>m.n), ult:p.meses.map(m=>m.ult), emp:p.meses.map(m=>m.emp), total:p.total, prom:p.prom, actual:p.actual, despues:p.despues, libre:p.libre, baja:p.baja&&p.baja.mk}))(cuoProy())")
    check(p['mk'] == ['2027-01', '2027-02', '2027-03', '2027-04', '2027-05', '2027-06'], f"meses después del abierto {p['mk']}")
    check(p['t'] == [100000, 100000, 101000, 1000, 1000, 1000] and p['n'] == [1, 1, 2, 1, 1, 1], f"monto y cantidad por mes {p['t']} {p['n']}")
    check(p['ult'][2] == ['Heladera'] and p['emp'][2] == ['Auriculares'] and p['ult'][5] == ['Auriculares'] and p['ult'][0] == [], f"terminan y empiezan {p['ult']} {p['emp']}")
    check(p['total'] == 304000 and p['prom'] == 50666.67 and p['actual'] == 120000 and p['baja'] == '2027-01' and p['despues'] == 0 and p['libre'] is None, f'totales {p}')
    check(p['total'] == page.evaluate('cuotasData().falta'), 'coincide con «falta pagar» cuando todo termina en 6 meses')
    page.evaluate("config.cuotas.push({id:'e',desc:'Tele',monto:10000,n:12,desde:'2026-12'})")
    p = page.evaluate("(p=>({despues:p.despues, libre:p.libre, t:p.meses[0].t}))(cuoProy())")
    check(p == {'despues': 50000, 'libre': None, 't': 110000}, f'lo que queda después del sexto mes {p}')
    page.evaluate("config.cuotas=[{id:'a',desc:'A',monto:1000,n:3,desde:'2026-11'}]")
    p = page.evaluate("(p=>({t:p.meses.map(m=>m.t), libre:p.libre, despues:p.despues}))(cuoProy())")
    check(p == {'t': [1000, 0, 0, 0, 0, 0], 'libre': '2027-02', 'despues': 0}, f'desde cuándo ya no hay cuotas {p}')
    h = page.evaluate('cuoProyHTML()').replace('\xa0', ' ')
    check('Desde febrero 2027 ya no tenés cuotas' in h, f'texto libre {h[:200]}')
    page.evaluate("config.cuotas=[{id:'a',desc:'A',monto:1000,n:2,desde:'2026-11'}]")
    check('No tenés cuotas comprometidas' in page.evaluate('cuoProyHTML()'), 'sin cuotas en los próximos meses')
    check(page.evaluate('totals().variables') == 0, 'no suma a los gastos del mes')
    check(not errs, f'sin errores {errs}'); ctx.close()

    for w, hh, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light'), (1280, 900, 'dark')]:
        label = f'cuotas6 {w} {theme}'
        print(f'\n== Cuotas próximos 6 meses (v4.29) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed, fecha=F)
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run=cuotas]')
        page.click('.sheet [data-run=cuotas]'); page.wait_for_selector('.sheet #cuo-proy')
        t = txt(page, '#cuo-proy')
        check('Próximos 6 meses' in t and '$ 304.000' in t and 'promedio $ 50.667' in t or 'promedio $ 50.666,67' in t, f'{label}: encabezado {t[:160]}')
        check(page.locator('#cuo-proy .cp-row').count() == 6, f'{label}: 6 filas')
        r3 = txt(page, '#cuo-proy .cp-row[data-mk="2027-03"]')
        check('$ 101.000' in r3 and 'termina: Heladera' in r3 and 'empieza: Auriculares' in r3 and '2 cuotas' in r3, f'{label}: fila de marzo {r3}')
        check('Desde enero 2027 pagás $ 100.000 por mes en cuotas ($ 20.000 menos que ahora)' in t, f'{label}: baja {t}')
        wmax = page.evaluate("document.querySelector('#cuo-proy .cp-row[data-mk=\"2027-03\"] .cp-bar i').style.width")
        check(wmax == '100%', f'{label}: el mes más alto llena la barra {wmax}')
        check(page.locator('.sheet #cuo-lista [data-cuo]').count() == 3, f'{label}: la lista sigue abajo')
        no_hscroll(page, w, label)
        page.wait_for_timeout(350); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v429-proy-{w}-{theme}.png'), full_page=True)
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

def medios_pago(b):
    """(v4.30, ítem 67) Medios de pago del mes: cálculo por medio y por grupo (contado, tarjeta, sin indicar), meses anteriores desde
    hist[].detalle.medios (sin repetidos, medio raro ignorado), hoja desde el menú, «Ver movimientos» filtra, vacío, totales intactos,
    sin cambio de esquema; 390/1280 claro/oscuro."""
    txt = lambda page, sel: page.inner_text(sel).replace('\xa0', ' ')
    movs = [{'id': 'm1', 'desc': 'Verdulería', 'monto': 10000, 'categoria': 'comida', 'fecha': '2026-12-04', 'ts': 1, 'medio': 'efectivo'},
            {'id': 'm2', 'desc': 'Kiosco', 'monto': 5000, 'categoria': 'comida', 'fecha': '2026-12-05', 'ts': 2, 'medio': 'efectivo'},
            {'id': 'm3', 'desc': 'Nafta', 'monto': 40000, 'categoria': 'transporte', 'fecha': '2026-12-06', 'ts': 3, 'medio': 'visa-nacion'},
            {'id': 'm4', 'desc': 'Farmacia', 'monto': 20000, 'categoria': 'salud', 'fecha': '2026-12-07', 'ts': 4, 'medio': 'transferencia'},
            {'id': 'm5', 'desc': 'Regalo', 'monto': 25000, 'categoria': 'otros', 'fecha': '2026-12-08', 'ts': 5}]
    histo = [{'mesLabel': 'Noviembre 2026', 'ingresos': 1, 'gastos': 1, 'ahorro': 0, 'detalle': {'medios': {'efectivo': {'t': 1000, 'n': 1}, 'mc-ciudad': {'t': 3000, 'n': 2}, 'raro': {'t': 99, 'n': 1}}}},
             {'mesLabel': 'Noviembre 2026', 'ingresos': 1, 'gastos': 1, 'ahorro': 0, 'detalle': {'medios': {'efectivo': {'t': 7, 'n': 1}}}},
             {'mesLabel': 'Octubre 2026', 'ingresos': 1, 'gastos': 1, 'ahorro': 0, 'detalle': {'porCat': {}}}]
    seed = {'config': {'ingresos': [{'id': 'i1', 'nombre': 'Empleo A', 'estimado': 900000, 'nota': ''}],
                       'gastos': [{'id': 'g1', 'nombre': 'Alquiler', 'estimado': 300000, 'categoria': 'vivienda', 'vence': 5, 'nota': ''}], 'presupuestos': {}, 'recibos': []},
            'current': {'mesLabel': 'Diciembre 2026', 'gastos': {'g1': {'real': '', 'pagado': False}}, 'ingresos': {'i1': {'real': '', 'cobrado': False}}, 'movimientos': movs},
            'history': histo,
            'meta': {'schemaVersion': 5, 'appVersion': '4.29', 'vistoNovedades': ['4.29'], 'bienvenida': 'vista', 'respaldo': {'ultimo': 1798000000000, 'base': 0, 'pospuesto': None}}}
    F = '2026-12-31T10:00:00'
    print('\n== Medios de pago (v4.30): cálculo')
    ctx, page, errs = new_page(b, 390, 844, seed=seed, fecha=F)
    d = page.evaluate("(d=>({t:d.t, n:d.n, g:d.grupos, f:d.filas.map(x=>[x.k,x.t,x.n,x.grupo,Math.round(x.pct)])}))(mediosData())")
    check(d['t'] == 100000 and d['n'] == 5, f"total del mes {d['t']} {d['n']}")
    check(d['f'] == [['visa-nacion', 40000, 1, 'tarjeta', 40], ['transferencia', 20000, 1, 'contado', 20], ['efectivo', 15000, 2, 'contado', 15]], f"filas de mayor a menor {d['f']}")
    g = d['g']
    check(g['contado']['t'] == 35000 and g['contado']['n'] == 3 and g['tarjeta']['t'] == 40000 and g['sin']['t'] == 25000 and g['sin']['n'] == 1 and round(g['sin']['pct']) == 25, f'grupos {g}')
    hl = page.evaluate('mediosHist()')
    check(hl == [{'k': 2026*12+10, 'mes': 'Noviembre 2026', 'contado': 1000, 'tarjeta': 3000, 'total': 4000}], f'meses anteriores: repetido vale el primero, medio raro fuera, sin medios fuera {hl}')
    check(page.evaluate('mediosData([]).t') == 0 and page.evaluate('mediosData([]).filas.length') == 0, 'sin movimientos')
    tot = page.evaluate('totals().variables')
    check(tot == 100000, f'no cambia los totales {tot}')
    check(page.evaluate("JSON.parse(localStorage.getItem('%smeta')).schemaVersion" % P) == 5, 'sin cambio de esquema')
    check(not errs, f'sin errores {errs}'); ctx.close()

    for w, hh, theme in [(390, 844, 'light'), (390, 844, 'dark'), (1280, 900, 'light'), (1280, 900, 'dark')]:
        label = f'medios {w} {theme}'
        print(f'\n== Medios de pago (v4.30) {label}')
        ctx, page, errs = new_page(b, w, hh, theme=theme, seed=seed, fecha=F)
        page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run=medios]')
        mi = txt(page, '.sheet [data-run=medios]')
        check('Contado $ 35.000' in mi and 'tarjeta $ 40.000' in mi and 'sin indicar $ 25.000' in mi, f'{label}: menú {mi}')
        page.click('.sheet [data-run=medios]'); page.wait_for_selector('.sheet #med-tot')
        t = txt(page, '#med-tot')
        check('$ 35.000' in t and '$ 40.000' in t and '$ 25.000' in t and '40 %' in t, f'{label}: cajas {t}')
        check(page.locator('#med-lista li').count() == 3, f'{label}: 3 medios')
        r = txt(page, '#med-lista [data-medio-f=efectivo]')
        check('Efectivo' in r and '2 gastos' in r and '$ 15.000' in r, f'{label}: fila efectivo {r}')
        check('1 movimiento no tiene medio de pago' in txt(page, '#med-sin-nota'), f'{label}: nota sin indicar')
        check('Noviembre 2026' in txt(page, '#med-hist') and '$ 3.000' in txt(page, '#med-hist'), f'{label}: meses anteriores')
        wmax = page.evaluate("document.querySelector('#med-lista [data-medio-f=\"visa-nacion\"] .an-bar i').style.width")
        check(wmax == '100%', f'{label}: el más alto llena la barra {wmax}')
        no_hscroll(page, w, label)
        page.wait_for_timeout(350); malos = page.evaluate(AUDIT_JS); check(not malos, f'{label}: contraste AA {malos[:3]}')
        page.screenshot(path=str(SHOTS / f'v430-medios-{w}-{theme}.png'), full_page=True)
        page.click('#med-lista [data-medio-ver=efectivo]'); page.wait_for_timeout(400)
        check(page.locator('.sheet').count() == 0 and page.input_value('#mov-buscar') == 'Efectivo', f'{label}: filtra en Movimientos')
        vis = page.evaluate("[...document.querySelectorAll('[data-act=mov-ver]')].map(x=>x.dataset.id)")
        check(sorted(vis) == ['m1', 'm2'] or page.evaluate('movFiltrados().length') == 2, f'{label}: solo los de efectivo {vis}')
        no_hscroll(page, w, label + ' filtro')
        check(not errs, f'{label}: sin errores {errs}'); ctx.close()

    print('\n== Medios de pago (v4.30): vacío')
    s2 = json.loads(json.dumps(seed)); s2['current']['movimientos'] = []; s2['history'] = []
    ctx, page, errs = new_page(b, 390, 844, seed=s2, fecha=F)
    page.click('.appbar [data-act=menu]'); page.wait_for_selector('.sheet [data-run=medios]')
    page.click('.sheet [data-run=medios]'); page.wait_for_selector('.sheet #med-vacio')
    check(page.locator('#med-tot').count() == 0 and page.locator('#med-hist').count() == 0, 'vacío: sin cajas ni tabla')
    check(not errs, f'vacío: sin errores {errs}'); ctx.close()

with sync_playwright() as pw:
    exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
    b = pw.chromium.launch(executable_path=exe) if exe else pw.chromium.launch()
    SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]  # SOLO=orden,instalar corre solo esas
    if not SOLO:
        for w, h in [(390, 844), (1280, 900)]:
            for theme in ['light', 'dark']:
                flujo(b, w, h, theme)
    for fn in [migracion, doble_copia, aviso_respaldo, respaldo_texto, deshacer, validacion, accesibilidad, redibujo, calendario, aviso_vence, ics, gcal, notif, anticipo, frecuencia, provision, debito, orden, instalar, analisis, movimientos, fijos2, experiencia, parciales, comprobantes, ahorro, archivo, resumen37, factura, simple40, recibos, recibo_detalle, recibo_evo, recibo_baja, servicios, importar, tickets, facturas_serv, espacio, respaldo_completo, arrastrar, ficha, lectura, primera_vez, aguinaldo, cobros, diacobro, recibo_pct, consultorio, ambitos, consres, consanual, ahorrotend, reales, anual, etiquetas, medios, tarjres, tarjfechas, cuotas, cuotas_proy, medios_pago]:
        if not SOLO or fn.__name__ in SOLO: fn(b)
    b.close()

print('\nRESULTADO:', 'TODO OK' if not fails else f'{len(fails)} FALLAS')
sys.exit(1 if fails else 0)
