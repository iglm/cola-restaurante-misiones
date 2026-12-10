# Espejo web de la cola restaurante

La cola puede vivir en dos vitrinas sin duplicar el mando:

1. **Tablero privado de trabajo:** tickets, campanadas, decisiones y mensajes, con botones para que la persona responsable apruebe, pida cambios o rechace.
2. **Espejo web de solo lectura:** una ruta del dominio propio, por ejemplo `/cola/`, que muestra estaciones, tickets y campanadas saneadas.

La sincronización lee el tablero por su acción declarada, elimina campos privados antes de publicar y sube una foto JSON atómica. Nunca se publican detalles internos, decisiones, mensajes, notas ni secretos. Las aprobaciones no se hacen desde la web pública.

Ejemplo de finca: el tablero privado es la cocina con el libro de órdenes; el espejo es la vitrina hacia la calle. Se ve qué plato va en la cola, en el fogón, en verificación y servido, sin que un transeúnte pueda mandar en la cocina.

Implementación de referencia de Lucas Mateo Tabares Franco: https://lucasmateo.cloud/cola/ , sincronizada aproximadamente cada 30 minutos y marcada con hora de actualización y aviso de dato viejo si la sincronización se atrasa.
