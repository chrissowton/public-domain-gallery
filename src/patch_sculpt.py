# sculpture in the library and the builder
rep('"Modern art to 1930","Botanical prints","In my gallery"];','"Modern art to 1930","Sculpture","Botanical prints","In my gallery"];')
rep('"Botanical prints":"B21"};','"Botanical prints":"B21","Sculpture":"S4"};')
s=s.replace('"Impressionist era and after","Modern art to 1930","Botanical prints"],PN=[','"Impressionist era and after","Modern art to 1930","Sculpture","Botanical prints"],PN=[')
s=s.replace('"Impressionist era","early 20th century","botanical prints"];','"Impressionist era","early 20th century","sculpture","botanical prints"];')
rep('if(r.f)l.unshift(`<a href="${fullURL(r)}" target="_blank" rel="noopener">Full-size image ↗</a>`);','if(r.f)l.unshift(`<a href="${fullURL(r)}" target="_blank" rel="noopener">${r.k==="s"?"Original 3D scan ↗":"Full-size image ↗"}</a>`);')
rep('const rows=[["Date",r.d],["Medium",(r.md||[]).join(", ")],["Size",size(r)],','const rows=[["Date",r.d],["Medium",(r.md||[]).join(", ")],["Size",r.k==="s"?(r.h?`${r.h} cm high`:null):size(r)],["3D scan",r.lic],')
# blueprint: sculptures as dots on the floor
rep('  const nm=R.name||"Room "+(k+1),fit=Math.floor(w/6.6);','  for(const f of l.floor||[])h+=`<circle cx="${x+f.u*sc}" cy="${cy}" r="${Math.max(2.5,.45*sc)}" fill="${on?"#ffd88a":"#ffffffcc"}"/>`;\n  const nm=R.name||"Room "+(k+1),fit=Math.floor(w/6.6);')
