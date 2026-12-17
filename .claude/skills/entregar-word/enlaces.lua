-- Deja en texto normal los enlaces [[así]] del vault. Los de internet siguen siendo enlaces.
function Link(enlace)
  if not enlace.target:match('^%a+:') and not enlace.target:match('^#') then
    return enlace.content
  end
end
