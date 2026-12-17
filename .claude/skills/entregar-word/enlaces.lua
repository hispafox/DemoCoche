-- Prepara el Markdown del vault para pasarlo a Word.

local FORMATO = 'gfm+yaml_metadata_block+wikilinks_title_after_pipe'

-- Los bloques de una sección de otro documento de la misma carpeta, desde su título hasta el siguiente.
local function seccion(documento, titulo)
  -- io.open no encuentra en Windows los nombres con acentos; fetch, sí.
  local bien, _, texto = pcall(pandoc.mediabag.fetch, documento .. '.md')
  if not bien or not texto then return nil end
  local bloques, dentro, nivel = {}, false, 0
  for _, bloque in ipairs(pandoc.read(texto, FORMATO).blocks) do
    if bloque.t == 'Header' then
      if dentro and bloque.level <= nivel then break end
      if pandoc.utils.stringify(bloque) == titulo then
        dentro, nivel = true, bloque.level
        bloque = pandoc.Header(nivel + 1, (titulo:gsub('^[%d.]+%s+', '')))
      end
    end
    if dentro then table.insert(bloques, bloque) end
  end
  return #bloques > 0 and bloques or nil
end

-- Lo incrustado de otro documento, ![[así#Sección]], se copia entero.
local function Para(parrafo)
  local signo, enlace = parrafo.content[1], parrafo.content[2]
  if #parrafo.content == 2 and signo.t == 'Str' and signo.text == '!' and enlace.t == 'Link' then
    local documento, titulo = enlace.target:match('^(.-)#(.+)$')
    local bloques = documento and seccion(documento, titulo)
    if bloques then return bloques end
    io.stderr:write('No encuentro lo incrustado: ' .. enlace.target .. '\n')
  end
end

-- Los enlaces [[así]] del vault quedan en texto normal. Los de internet siguen siendo enlaces.
local function Link(enlace)
  if not enlace.target:match('^%a+:') and not enlace.target:match('^#') then
    return enlace.content
  end
end

-- Las tablas, con el estilo con bordes que trae el Word de la casa y la cabecera en negrita.
local function Table(tabla)
  tabla.attributes['custom-style'] = 'Table Grid'
  for _, fila in ipairs(tabla.head.rows) do
    for _, celda in ipairs(fila.cells) do
      for _, bloque in ipairs(celda.contents) do
        bloque.content = { pandoc.Strong(bloque.content) }
      end
    end
  end
  return tabla
end

return { { Para = Para }, { Link = Link, Table = Table } }
