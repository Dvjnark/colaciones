# Pedidos de colaciones: puesta en marcha

La app es una sola página (`index.html`). Los datos (menú, horarios, empresas, claves y pedidos) viven en Firebase, el servicio de Google, y la página se sirve gratis desde GitHub Pages. Para unas 10 empresas, el plan gratuito de Firebase (Spark) alcanza de sobra y no pide tarjeta.

## 1. Crear el proyecto en Firebase

1. Entra a https://console.firebase.google.com con tu cuenta de Google y elige **Crear un proyecto**. Ponle por nombre, por ejemplo, `colaciones-prima`. Puedes desactivar Google Analytics porque no se usa.
2. En el menú de la izquierda ve a **Compilación → Authentication → Comenzar**. En **Método de acceso**, habilita **Correo electrónico/contraseña** (solo la primera opción) y guarda.
3. Ve a **Compilación → Firestore Database → Crear base de datos**. Elige **modo de producción**. Como ubicación, usa `southamerica-west1 (Santiago)` si aparece; si no, `southamerica-east1 (São Paulo)`. **La ubicación no se puede cambiar después.**
4. En Firestore, abre la pestaña **Reglas**, borra lo que tenga, pega el contenido completo de `firestore.rules` y aprieta **Publicar**.

## 2. Conectar la página con tu proyecto

5. Ve al engranaje → **Configuración del proyecto → General → Tus apps** y aprieta el ícono web `</>`. Registra la app con el nombre `colaciones-web` y no marques Firebase Hosting.
6. Firebase te muestra un bloque `const firebaseConfig = { ... }`. Copia esos seis valores y pégalos en `index.html`, en la sección marcada como `PEGAR AQUÍ LA CONFIGURACIÓN DE FIREBASE`. Estos datos no son secretos: lo que protege la información son las reglas del paso 4.

## 3. Crear las cuentas de administración

7. En **Authentication → Usuarios → Agregar usuario**, crea la cuenta de tu prima con su correo y una clave de al menos 6 caracteres. Repite el paso para crear la tuya.
8. Copia el **UID de usuario** de cada cuenta. Es la columna larga que aparece en la lista.
9. En **Firestore Database → Datos → Iniciar colección**, crea una colección llamada `admins`. Agrega un documento por cada administrador: el **ID del documento** es el UID que copiaste, y el documento lleva un campo `nombre` (tipo string) con el nombre de la persona.

Solo las cuentas que estén en `admins` ven la administración. Las empresas nunca se crean desde la consola: se crean desde la app.

## 4. Publicar la página en GitHub Pages

10. En GitHub, crea un repositorio **público** llamado `colaciones` y sube `index.html`. Puedes usar **Add file → Upload files** desde el navegador.
11. En el repositorio, ve a **Settings → Pages**. En **Source** elige **Deploy from a branch**, rama `main` y carpeta `/ (root)`, y guarda. En uno o dos minutos la app queda disponible en `https://TU-USUARIO.github.io/colaciones/`.
12. De vuelta en Firebase, ve a **Authentication → Configuración → Dominios autorizados → Agregar dominio** y agrega `TU-USUARIO.github.io`.

## 5. Primera prueba

13. Abre el enlace y entra con tu correo de administrador. La primera vez se crea sola la configuración (el menú, la hora de apertura y los cortes).
14. Escribe el menú y aprieta **Guardar menú**. Revisa los horarios y aprieta **Guardar horarios**.
15. Agrega las empresas con su nombre y dirección. Cada una recibe un usuario (EMP01, EMP02…) y una clave de 6 números, que se muestran en la lista.
16. En otro computador, o en una ventana de incógnito, entra como `EMP01` con su clave y haz un pedido. Debería aparecerle al instante a la administración.

## Cómo funciona

- **Turnos:** cada turno recibe pedidos hasta su hora de corte, y el corte del último turno es el cierre del día. Se pueden agregar o quitar turnos. La hora que vale es la del servidor de Google, en horario de Santiago, y no la del teléfono de quien pide.
- **Pedidos en partes:** cada envío queda registrado con su hora, y la tabla los suma por empresa.
- **Claves:** el botón **Nueva clave** crea una cuenta nueva para esa empresa, y la anterior deja de funcionar de inmediato.
- **Excel:** se puede descargar el del día, el de los últimos 7 días o el de un mes completo. Trae tres hojas: total por empresa, total por día y el detalle de cada pedido con hora, turno y plato.
- **Historial:** nada se borra al terminar el día; todos los días quedan guardados en la base de datos.

## Limitaciones conocidas del piloto

- En la lista de empresas, la administración ve las claves en texto, para poder dárselas de nuevo a los encargados. Esto es aceptable para el piloto. En una versión mayor convendría reemplazarlo por un restablecimiento de clave.
- Cuando se genera una clave nueva, la cuenta antigua queda huérfana en Authentication, aunque sin ningún acceso. Puedes borrarla a mano cuando quieras.
- El corte de la hora de cierre se controla en la página. Si alguien manipulara la página, podría enviar un pedido después del cierre, pero ese pedido quedaría registrado con la hora real del servidor y la administración lo vería.
