Una característica muy poderosa de Cursor son las menciones con arroba (@) en el chat. Esto permite incorporar referencias específicas en tus solicitudes a la IA:

@ para archivos o símbolos del código
Al escribir @ en el chat, aparecerá un autocompletado con nombres de archivos de tu proyecto y funciones/clases definidas. Por ejemplo, si tienes un archivo utils.py, al poner @uti tal vez te sugiera @utils.py. Selecciónalo y eso insertará una referencia a ese archivo. Entonces la IA sabrá que debe considerar el contenido de utils.py al responder. Igualmente con funciones: @mi_funcion le haría incluir la definición de mi_funcion (si la puede encontrar) en el contexto. Esto es muy útil para hacer preguntas globales sin copiar-pegar todo el código.

Ejemplo: "¿@utils.py tiene alguna función recursiva? Si es así, ¿cuál es su complejidad?" Aquí la IA buscará en utils.py, verá las funciones y detectará si alguna es recursiva, luego responderá.
@Codebase o Ctrl+Enter
Modo de búsqueda en todo el código. Si no quieres especificar archivo, puedes pedir: "@Codebase: encuentra dónde se calcula la variable global TOTAL". Cursor buscará en todo el proyecto ocurrencias relevantes. De hecho, pulsar Ctrl+Enter en el chat a secas hace algo similar: usar todo el codebase como contexto para la respuesta. Esto sirve para preguntas globales. Por ejemplo: "¿Dónde se usa la librería NumPy en este proyecto? @Codebase". Te listará lugares o explicará el uso a nivel general.

@Web – Búsqueda en la web
Esto es sorprendente: puedes permitir que la IA haga una búsqueda web en vivo y use esos resultados para responder. Es útil para cosas como "¿Cuál es la versión más reciente de Python? @Web". Cursor hará la consulta en internet y te dará la respuesta actualizada (p.ej., "La versión estable más reciente es 3.x lanzada en 2025..."). También puede servir para buscar documentación en línea: "@Web ¿Cómo se usa la función dropna de pandas?". Asegúrate de tener internet activo.

Precaución: Al usar @Web, la IA podría traer información de la web. Comprueba las fuentes porque puede que la respuesta incluya datos de terceros. Además, evita con @Web buscar cosas irrelevantes al código, pues no es un navegador general, sino una ayuda puntual.
@Docs – Documentación personalizada
Puedes agregar fuentes de documentación para que la IA las use. Por ejemplo, si tu proyecto usa una biblioteca poco común, puedes alimentarle su documentación. Haciéndolo:

Escribe @Docs y elige Add new doc. Te pedirá una URL. Ingresa la URL de la documentación oficial de esa librería (por ejemplo, la página HTML o PDF).
Le das un nombre a esa doc, digamos "MiLibreriaAPI".
A partir de entonces, puedes hacer @MiLibreriaAPI en tus preguntas, y Cursor usará el contenido de ese enlace para responder. Por ejemplo, "@MiLibreriaAPI ¿Cuál es la función para inicializar el motor?".
Esta funcionalidad es fantástica para entornos corporativos (puedes cargar tus docs internas) o para librerías no soportadas comúnmente. Recuerda que debes tener permiso de acceder a esa doc y que cargarla puede tardar unos segundos.
Puedes gestionar la lista de docs agregadas en los ajustes (Features tab).
@Imagen – Soporte de imágenes
Cursor incluso permite que subas/imputes imágenes en el chat. Por ejemplo, un diagrama o un boceto de interfaz. La IA podría describir la imagen y hasta generar código a partir de ella (imaginemos que dibujaste un prototipo de página web, la IA intenta generar el HTML/CSS). Para usarlo, hay un botón de imagen debajo del input de chat, o arrastra-una imagen dentro. Este es un campo muy avanzado (y sujeto a limitaciones de los modelos con visión). En Python puro tal vez no lo uses, pero es bueno saber que existe.

 

Las menciones @ te permiten enriquecer las consultas con contexto adicional. Ejemplo práctico: Supongamos que tienes dos archivos, main.py y module.py, y quieres que la IA revise cómo interactúan. Podrías preguntar: "¿La función procesar_datos en @module.py es llamada correctamente desde @main.py?" – la IA abrirá ambos, buscará la llamada, y te dirá "Sí, en main.py línea 30 se llama con los parámetros correctos" o "No, se espera 3 parámetros, pero estás pasando 2". Esto evita que tú manualmente tengas que describir todo.