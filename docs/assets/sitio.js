/* gladysdiaz.mx — comportamiento del sitio (sin dependencias) */
(function () {
  "use strict";
  var reducir = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------------- menú de escritorio: abrir con teclado o clic */
  document.querySelectorAll(".menu > li > button").forEach(function (b) {
    b.addEventListener("click", function () {
      var li = b.parentElement, abierto = li.classList.toggle("abierto");
      b.setAttribute("aria-expanded", abierto ? "true" : "false");
      document.querySelectorAll(".menu > li.abierto").forEach(function (o) {
        if (o !== li) { o.classList.remove("abierto"); o.firstElementChild.setAttribute("aria-expanded", "false"); }
      });
    });
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".menu")) document.querySelectorAll(".menu > li.abierto").forEach(function (o) {
      o.classList.remove("abierto"); o.firstElementChild.setAttribute("aria-expanded", "false");
    });
  });

  /* ---------------- cajón móvil */
  var cajon = document.querySelector(".cajon"), botonMenu = document.querySelector(".boton-menu");
  function cerrarCajon() { if (!cajon) return; cajon.classList.remove("abierto"); botonMenu.setAttribute("aria-expanded", "false"); document.body.style.overflow = ""; botonMenu.focus(); }
  if (cajon && botonMenu) {
    botonMenu.addEventListener("click", function () {
      cajon.classList.add("abierto"); botonMenu.setAttribute("aria-expanded", "true"); document.body.style.overflow = "hidden";
      var c = cajon.querySelector(".cajon-cerrar"); if (c) c.focus();
    });
    cajon.querySelector(".cajon-cerrar").addEventListener("click", cerrarCajon);
    cajon.querySelector(".cajon-fondo").addEventListener("click", cerrarCajon);
    cajon.querySelectorAll(".cajon-lista > li > button").forEach(function (b) {
      b.addEventListener("click", function () {
        var sub = b.nextElementSibling, ab = sub.classList.toggle("abierto");
        b.setAttribute("aria-expanded", ab ? "true" : "false");
      });
    });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      if (cajon && cajon.classList.contains("abierto")) cerrarCajon();
      document.querySelectorAll(".menu > li.abierto").forEach(function (o) { o.classList.remove("abierto"); o.firstElementChild.setAttribute("aria-expanded", "false"); });
    }
  });

  /* ---------------- carrusel de inicio */
  var car = document.querySelector(".carrusel");
  if (car) {
    var diap = car.querySelectorAll(".diapositiva"), puntos = car.querySelectorAll(".carrusel-puntos button"),
        leyenda = car.querySelector(".carrusel-leyenda"), i = 0, t = null;
    function ir(n) {
      diap[i].classList.remove("activa"); puntos[i].removeAttribute("aria-current");
      i = (n + diap.length) % diap.length;
      diap[i].classList.add("activa"); puntos[i].setAttribute("aria-current", "true");
      var l = diap[i].getAttribute("data-leyenda"); if (leyenda) leyenda.innerHTML = l || "";
    }
    function auto() { if (reducir) return; clearInterval(t); t = setInterval(function () { ir(i + 1); }, 6000); }
    car.querySelector(".carrusel-flecha.ant").addEventListener("click", function () { ir(i - 1); auto(); });
    car.querySelector(".carrusel-flecha.sig").addEventListener("click", function () { ir(i + 1); auto(); });
    puntos.forEach(function (p, n) { p.addEventListener("click", function () { ir(n); auto(); }); });
    car.addEventListener("mouseenter", function () { clearInterval(t); });
    car.addEventListener("mouseleave", auto);
    var x0 = null;
    car.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    car.addEventListener("touchend", function (e) {
      if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 40) { ir(dx < 0 ? i + 1 : i - 1); auto(); } x0 = null;
    });
    auto();
  }

  /* ---------------- ficha: miniaturas */
  var principal = document.querySelector(".ficha-principal img");
  document.querySelectorAll(".miniaturas button").forEach(function (b, n, todas) {
    b.addEventListener("click", function () {
      principal.src = b.getAttribute("data-grande"); principal.alt = b.getAttribute("data-alt");
      principal.parentElement.setAttribute("data-indice", n);
      principal.parentElement.classList.toggle("provisional", b.hasAttribute("data-prov"));
      todas.forEach(function (o) { o.removeAttribute("aria-current"); }); b.setAttribute("aria-current", "true");
    });
  });

  /* ---------------- visor de imágenes */
  var visor = document.querySelector(".visor");
  if (visor) {
    var vImg = visor.querySelector("img"), vPie = visor.querySelector(".visor-pie"), lista = [], pos = 0, origen = null;
    function mostrar(n) { pos = (n + lista.length) % lista.length; vImg.src = lista[pos].src; vImg.alt = lista[pos].alt; vPie.textContent = lista[pos].alt; }
    function abrir(grupo, n, el) {
      lista = grupo; origen = el; mostrar(n); visor.classList.add("abierto"); document.body.style.overflow = "hidden";
      visor.querySelector(".visor-ant").hidden = visor.querySelector(".visor-sig").hidden = lista.length < 2;
      visor.querySelector(".visor-cerrar").focus();
    }
    function cerrar() { visor.classList.remove("abierto"); document.body.style.overflow = ""; if (origen) origen.focus(); }
    visor.querySelector(".visor-cerrar").addEventListener("click", cerrar);
    visor.querySelector(".visor-ant").addEventListener("click", function () { mostrar(pos - 1); });
    visor.querySelector(".visor-sig").addEventListener("click", function () { mostrar(pos + 1); });
    visor.addEventListener("click", function (e) { if (e.target === visor) cerrar(); });
    document.addEventListener("keydown", function (e) {
      if (!visor.classList.contains("abierto")) return;
      if (e.key === "Escape") cerrar(); if (e.key === "ArrowLeft") mostrar(pos - 1); if (e.key === "ArrowRight") mostrar(pos + 1);
    });
    document.querySelectorAll("[data-visor]").forEach(function (el) {
      el.addEventListener("click", function () {
        var nombre = el.getAttribute("data-visor"), grupo = [], n = 0;
        document.querySelectorAll('[data-visor="' + nombre + '"]').forEach(function (o, k) {
          grupo.push({ src: o.getAttribute("data-grande"), alt: o.getAttribute("data-alt") || "" });
          if (o === el) n = k;
        });
        if (el.classList.contains("ficha-principal")) {
          grupo = []; document.querySelectorAll(".miniaturas button").forEach(function (m) { grupo.push({ src: m.getAttribute("data-grande"), alt: m.getAttribute("data-alt") }); });
          if (!grupo.length) grupo.push({ src: el.getAttribute("data-grande"), alt: el.getAttribute("data-alt") });
          n = parseInt(el.getAttribute("data-indice") || "0", 10);
        }
        abrir(grupo, n, el);
      });
    });
  }

  /* ---------------- años repetidos en cronologías */
  function marcarRepetidos() {
    document.querySelectorAll(".cronologia").forEach(function (ol) {
      var prev = null;
      ol.querySelectorAll(":scope > li").forEach(function (li) {
        if (li.hidden) return;
        var a = li.querySelector(".anio"); if (!a) return;
        var t = a.textContent.trim(); li.classList.toggle("repetido", t === prev); prev = t;
      });
    });
  }
  marcarRepetidos();

  /* ---------------- filtros de exposiciones */
  var filtros = document.querySelectorAll(".filtros button");
  filtros.forEach(function (b) {
    b.addEventListener("click", function () {
      var f = b.getAttribute("data-filtro");
      filtros.forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); });
      document.querySelectorAll(".cronologia > li").forEach(function (li) {
        var tipos = li.getAttribute("data-tipos").split(" ");
        li.hidden = !(f === "todas" || tipos.indexOf(f) > -1);
      });
      marcarRepetidos();
    });
  });

  /* ---------------- copiar correo */
  var copiar = document.querySelector("[data-copiar]");
  if (copiar) copiar.addEventListener("click", function () {
    var aviso = document.querySelector(".aviso-copia"), txt = copiar.getAttribute("data-copiar");
    function ok() { aviso.textContent = "Correo copiado: " + txt; }
    function no() { aviso.textContent = "No se pudo copiar; selecciona el correo y cópialo a mano."; }
    try { navigator.clipboard.writeText(txt).then(ok, no); } catch (e) { no(); }
  });
})();
