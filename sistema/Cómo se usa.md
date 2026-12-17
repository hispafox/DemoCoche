---
tipo: sistema
---

# Cómo se usa

Hay tres maneras de entrar, y las tres leen los mismos documentos.

| | Para qué va mejor | Qué necesitas |
|---|---|---|
| **Obsidian** | Leer, buscar y ver cómo se enlaza todo | Obsidian, que es gratuito |
| **El chat de Claude, con Google Drive** | Preguntar y proponer | Tu cuenta de Claude y la carpeta en Drive |
| **Claude Code** | Todo, también aplicar cambios y preguntar a los agentes | Claude Code y la carpeta en tu equipo |

## En Obsidian

1. Descarga el repositorio o clónalo.
2. En Obsidian, «Abrir carpeta como bóveda» y elige `DemoCoche`.
3. Empieza por [[Inicio]].

La vista de grafo pinta el coche de azul, la tostadora de naranja, los departamentos de verde, los proveedores de amarillo, las familias de rojo, y las demos, los procesos y esta documentación de morado.

## En el chat, con Google Drive

1. Sube a una carpeta de Drive llamada «DemoCoche» las carpetas `proyectos`, `proveedores`, `familias`, `departamentos` y `plantillas`. Para empezar basta con las del coche y la tostadora.
2. En Claude, crea un proyecto tuyo y conecta Google Drive.
3. Copia el texto de `CLAUDE.md` en las instrucciones del proyecto y añade esta línea al final:

```
Busca en la carpeta «DemoCoche» de Google Drive y en ningún otro sitio.
```

4. Comprueba que lee los documentos con una pregunta que ya sepas contestar:

```
¿Qué fusible general lleva el coche de reparto? Dime el documento y la sección.
```

Tiene que decir 50 A, en «P-301 Electrónica de control», sección 2.

5. Las imágenes que van dentro de los documentos no se leen desde Drive. Pregunta por su descripción, que está en `Diagramas`, o arrastra la imagen al chat.
6. Para usar una skill en el chat, comprime su carpeta en un ZIP y súbela a las skills de tu cuenta.

> [!tip] Un proyecto por persona
> Cada uno crea su proyecto, con las mismas instrucciones y la misma carpeta de Drive. Todos preguntan a los mismos documentos, y cada conversación es de quien la abre.

## En Claude Code

1. Abre la carpeta `DemoCoche`.
2. Pregunta. Las reglas, las skills y los agentes ya están dentro.

## Con cuentas de equipo

- **Cada persona, su cuenta.** En los planes de equipo, cada puesto es de una persona.
- **Compartir un proyecto de Claude** se puede en Team, pero a un proyecto compartido no se le añaden archivos desde Drive. Por eso aquí se comparte la carpeta.
- **Los permisos los pone Drive.** Cada uno ve en Claude lo que ya podía ver en Drive.
- **Las skills se comparten** en Team, con personas concretas o con toda la organización.

*Comprobado en la ayuda de Claude el 17-12-2026.*
