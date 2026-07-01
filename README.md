# **SPOTIPI \- Proyecto final  Asignatura IDC 2026**

# 

# Anexo 

**1. Anexo**

**2. Contexto y Objetivos**

**3. Trabajo Realizado y metodología**

  3.1 Cliente proveedor

  3.2. Cliente receptor

**4. Resultados**

**5. Problemas y soluciones**

**6. Conclusiones**

## 

# Contexto y Objetivos 

A la hora de empezar un nuevo proyecto siempre intento pensar en formas de aplicar la tecnología a soluciones estéticas. En este caso este proyecto nació de mi gusto por la música y el arte de las portadas de los álbumes que escucho. Me podría pasar horas mirando carátulas de álbumes, de igual forma que hacían mis padres con los vinilos cuando eran jóvenes. 

Pero en esta sociedad cada vez más digitalizada hay cada vez menos oportunidades, o más bien menos incentivos, para disfrutar de la música a través del medio físico: cada vez los discos y vinilos son más caros, estos duran unas pocas décadas antes de que se estropeen, ocupan mucho espacio. Por el contrario, hacer uso de aplicaciones de “streaming” como spotify es una solución más cómoda y eficiente al método físico, pese a que existe la  contrapartida de no poder disfrutar de los productos en físico, como bien hacen los coleccionistas y aficionados del medio.

Mi idea consiste en crear un puente entre lo físico y lo digital, permitiendo al usuario disfrutar de una o múltiples terminales gráficas que muestran por pantalla la carátula del álbum que está escuchando en ese momento el usuario:


# Trabajo Realizado y metodología

Este proyecto consiste en dos partes fundamentales: Un script escrito en python que interactúa con el API de spotify y obtiene la información del usuario en tiempo real, y un script escrito en C++ que podrá ser ejecutado por uno o más esp32 (o similares), cada uno recibiendo en tiempo real la información transmitida desde el dispositivo que esté ejecutando el script de python y la mostrará por una pantalla e-ink.  

La comunicación entre el servidor y los clientes se lleva a cabo mediante un modelo Pub \- Sub, haciendo uso del protocolo MQTT para el paso de imágenes. Más específicamente, tanto el servidor como los clientes se conectan  al broker público [broker.hivemq.com](http://broker.hivemq.com) y se suscriben al topic “esp32/cover”. *nota: para el programador es muy sencillo modificar el código para suscribir a ambos a más tópicos si se desea ampliar la funcionalidad, más información en la guía del programador.*


## Cliente proveedor 

Para proveer a las esp32 con la imágen que se desea mostrar por pantalla, es necesario un proceso que interactúe con el API de spotify y solicite la información en tiempo real, para después enviarla a todos los clientes. Por eso he creado un script en python donde el usuario deberá proveer su  ID de desarrollador y número secreto (se especifica cómo obtener estos datos en la guía para el usuario), y éste entrará en bucle, enviando la información obtenida a través de las llamadas a la API en tiempo real. Esta información se envía al broker de hivemq con el tópico “esp32/cover” de forma periódica dado un periodo determinado, que puede ser especificado por el usuario.

Este script puede ser ejecutado en cualquier momento, tanto en primer plano, como un “daemon” que se ejecute al encender el ordenador, o de cualquier otra forma. 


## Cliente receptor 

Cada cliente receptor se conecta a la wifi configurada en el script al encenderse, y al conectarse se conecta al broker de hivemq y se subscribe al tópico “esp32/cover”. Al suscribirse, configura un “callback” para cuando llegue un mensaje y se queda en bucle. En el momento en el que recibe un mensaje, procesa la imagen para que pueda ser visible, y queda a la espera de un nuevo mensaje. 


# Resultados 

Como resultado, he obtenido un producto final que cumple su propósito, aunque debido a problemas explicados en el apartado de “Problemas”, no se ha podido cumplir la idea de mostrar la imagen por pantalla, por lo que en lugar de eso la imagen se muestra por la consola conectada al puerto serial de la esp32. 


Además de las capturas de pantalla, adjunto un video demostrativo del funcionamiento de la aplicación: [https://youtu.be/ZJ54NCOJ180?si=DvReFe4mtyBWuxbG](https://youtu.be/ZJ54NCOJ180?si=DvReFe4mtyBWuxbG) 

# Problemas y soluciones

A lo largo del desarrollo han ocurrido varios percances, en un principio la idea original era que la propia esp32 pudiese recibir la información de la API de spotify directamente, incluso el propio audio de la canción en tiempo real. Además, esta misma se encargaría de conectarse a un altavoz mediante Bluetooth y retransmitiría la canción por el altavoz, además de mostrar la portada del álbum por la pantalla. 

Sin  embargo y lamentablemente, la API de spotify no permite obtener el audio en directo de la canción, por lo que las opciones se verían reducidas a: ejecutar el propio spotify dentro de la esp32, cosa que resulta virtualmente imposible debido a la limitación de potencia que presenta la esp32, o ejecutar spotify desde otro dispositivo y que este se encargue de transmitir la información al microcontrolador. 

Por otro lado, la pantalla utilizada para este proyecto es una **Epaper Module de WeAct Studios,** es una marca china que no tiene soporte de librerías, a diferencia de pantallas como las de **seeed studios** o similares. Resulta que estas pantallas, al contrario que con las pantallas LCD, funcionan enviando un pulso de electricidad que representa la nueva imagen que se quiere mostrar, pero la mayoría del tiempo la pantalla debe permanecer sin voltaje, porque de lo contrario la pantalla dejará de funcionar. 

Pues bien, mientras hacía pruebas con la pantalla para mostrar una imagen, rompí la pantalla al administrar demasiado voltaje durante demasiado tiempo, por lo que me quedé sin la única pantalla que tenía para el desarrollo del proyecto.

Como solución a este problema decidí que la mejor opción que tenía era la de, en lugar de mostrar la imágen por la pantalla en físico, mostrar la imagen por pantalla a modo de demostración.

# Conclusiones 

El proyecto comenzó con un objetivo demasiado ambicioso, teniendo en cuenta las limitaciones de potencia que tienen este tipo de microcontroladores, además las limitaciones de la API de spotify hizo casi imposible crear una solución centralizada dentro del esp32, sin embargo estos problemas me llevaron a optar por una solución distribuida, la cual puede dar lugar a setups muy entretenidos, como podrían ser una galería de un artista, donde las pantallas muestre la música de su último disco, o un uso más personal, donde se pueda colocar una de estas pantallas junto a un tocadiscos inteligente que esté conectado a spotify.  

En definitiva creo que, pese a que el proyecto se ha desviado bastante de la idea original, y que han habido varios fallos importantes a lo largo del desarrollo, creo que el resultado del proyecto ha sido satisfactorio.
