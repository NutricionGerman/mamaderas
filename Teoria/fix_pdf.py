"""Replace the generarPDF function with a clean clinical PDF design."""

with open('tp6-teoria.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find start and end of the function
start_marker = '    function generarPDF() {'
end_marker = '      pdf.save(`Plan_${nombre.replace(/\\s/g,\'_\')}.pdf`);\n    }'

start_idx = content.find(start_marker)
end_idx = content.find(end_marker)

if start_idx == -1 or end_idx == -1:
    print(f"ERROR: markers not found. start={start_idx}, end={end_idx}")
    # Try alternate end marker
    end_marker2 = "pdf.save(`Plan_${nombre.replace"
    end_idx2 = content.find(end_marker2)
    print(f"Alternate end marker at: {end_idx2}")
else:
    end_idx += len(end_marker)
    print(f"Found function at [{start_idx}:{end_idx}]")
    print("Current function snippet:", repr(content[start_idx:start_idx+80]))

    new_function = '''    function generarPDF() {
      if (typeof window.jspdf === 'undefined') { alert('Las librerías PDF aún se están cargando. Intentá en un momento.'); return; }
      const { jsPDF } = window.jspdf;

      const nombre   = document.getElementById('adv_nombre').value.trim() || 'No especificado';
      const peso     = document.getElementById('adv_peso').value  || '—';
      const meses    = document.getElementById('adv_meses').value || '—';
      const notas    = document.getElementById('adv_notas').value.trim() || 'Sin recomendaciones adicionales.';
      const agua     = document.getElementById('adv_agua_toma').textContent;
      const cac      = document.getElementById('adv_cac_toma').textContent;
      const req      = document.getElementById('adv_req_hidrico').textContent;
      const vol      = document.getElementById('adv_vol_formula').textContent;
      const kcalT    = document.getElementById('adv_kcal').value || '—';
      const tipo     = document.getElementById('adv_tipo').value === 'inicio' ? 'Inicio' : 'Continuación';
      const rows     = [];
      document.querySelectorAll('#adv_schedule tr').forEach(tr => {
        rows.push(Array.from(tr.cells).map(c => c.textContent));
      });

      const pdf  = new jsPDF('p', 'mm', 'a4');
      const W    = pdf.internal.pageSize.getWidth();
      const BLUE      = [30, 100, 200];
      const BLUE_LITE = [240, 246, 255];
      const GRAY      = [100, 110, 130];
      const DARK      = [30, 35, 45];
      const WHITE     = [255, 255, 255];
      let y = 0;

      /* ── ENCABEZADO ─────────────────────────────── */
      pdf.setFillColor(...BLUE); pdf.rect(0, 0, W, 28, 'F');
      pdf.setTextColor(...WHITE); pdf.setFontSize(16); pdf.setFont('helvetica','bold');
      pdf.text('Plan de Alimentación — Mamaderas', W/2, 12, {align:'center'});
      pdf.setFontSize(8); pdf.setFont('helvetica','normal');
      pdf.text('Cátedra de Nutrición Infantil  ·  ' + new Date().toLocaleDateString('es-AR'), W/2, 21, {align:'center'});
      y = 36;

      /* ── DATOS DEL PACIENTE ─────────────────────── */
      pdf.setFillColor(...BLUE_LITE); pdf.roundedRect(10, y-2, W-20, 22, 2, 2, 'F');
      pdf.setDrawColor(...BLUE); pdf.setLineWidth(0.4); pdf.roundedRect(10, y-2, W-20, 22, 2, 2, 'S');
      // Etiquetas
      pdf.setTextColor(...GRAY); pdf.setFontSize(7); pdf.setFont('helvetica','normal');
      pdf.text('PACIENTE', 14, y+4);
      pdf.text('EDAD', 95, y+4); pdf.text('PESO', 125, y+4);
      pdf.text('FÓRMULA', 150, y+4); pdf.text('KCAL/DÍA', 175, y+4);
      // Valores
      pdf.setTextColor(...DARK); pdf.setFontSize(10); pdf.setFont('helvetica','bold');
      pdf.text(nombre, 14, y+13);
      pdf.setFontSize(9);
      pdf.text(meses+' m', 95, y+13); pdf.text(peso+' kg', 125, y+13);
      pdf.text(tipo, 150, y+13); pdf.text(kcalT+' kcal', 175, y+13);
      y += 28;

      /* ── SECCIÓN HELPER ─────────────────────────── */
      const seccion = (titulo, yy) => {
        pdf.setTextColor(...BLUE); pdf.setFontSize(9); pdf.setFont('helvetica','bold');
        pdf.text(titulo.toUpperCase(), 10, yy);
        pdf.setDrawColor(...BLUE); pdf.setLineWidth(0.5);
        pdf.line(10, yy+1.5, W-10, yy+1.5);
      };

      /* ── RESULTADOS ─────────────────────────────── */
      seccion('Resultados del cálculo', y); y+=6;
      const cards = [
        {l:'Req. Hídricos', v:req+' ml/día'},
        {l:'Vol. Fórmula',  v:vol+' ml/día'},
        {l:'Agua / Toma',   v:agua+' ml'},
        {l:'Cacitos / Toma',v:cac+' med.'},
      ];
      const cw = (W-24)/4;
      cards.forEach((c,i) => {
        const cx = 10 + i*(cw+1.3);
        pdf.setFillColor(...BLUE_LITE); pdf.roundedRect(cx, y, cw, 20, 2, 2, 'F');
        pdf.setDrawColor(...BLUE); pdf.setLineWidth(0.3); pdf.roundedRect(cx, y, cw, 20, 2, 2, 'S');
        pdf.setTextColor(...GRAY); pdf.setFontSize(7); pdf.setFont('helvetica','normal');
        pdf.text(c.l, cx+cw/2, y+7, {align:'center'});
        pdf.setTextColor(...BLUE); pdf.setFontSize(11); pdf.setFont('helvetica','bold');
        pdf.text(c.v, cx+cw/2, y+16, {align:'center'});
      });
      y += 26;

      /* ── PLANIFICADOR ───────────────────────────── */
      seccion('Planificador diario de tomas', y); y+=6;
      const cols = [28, 113, 34];
      const hdrs = ['Hora', 'Preparación', 'kcal/toma'];
      // Encabezado tabla
      pdf.setFillColor(...BLUE); pdf.rect(10, y, W-20, 8, 'F');
      pdf.setTextColor(...WHITE); pdf.setFontSize(8); pdf.setFont('helvetica','bold');
      let tx = 13;
      hdrs.forEach((h,i) => { pdf.text(h, tx, y+5.5); tx+=cols[i]; });
      y+=8;
      // Filas
      rows.forEach((row,idx) => {
        const rh = 7;
        pdf.setFillColor(idx%2===0 ? 248 : 255, idx%2===0 ? 250 : 255, idx%2===0 ? 252 : 255);
        pdf.rect(10, y, W-20, rh, 'F');
        pdf.setDrawColor(220,225,235); pdf.setLineWidth(0.15);
        pdf.line(10, y+rh, W-10, y+rh);
        pdf.setTextColor(...DARK); pdf.setFontSize(8); pdf.setFont('helvetica','normal');
        tx=13;
        row.forEach((cell,i) => { pdf.text(cell, tx, y+5); tx+=cols[i]; });
        y+=rh;
      });
      // Borde exterior
      pdf.setDrawColor(...BLUE); pdf.setLineWidth(0.4);
      pdf.rect(10, y-rows.length*7-8, W-20, rows.length*7+8, 'S');
      y+=8;

      /* ── AC RECOMENDACIONES ─────────────────────── */
      if (document.getElementById('adv_ac_recs').style.display !== 'none') {
        const txt = document.getElementById('adv_ac_recs_content').innerText;
        seccion('Recomendaciones de alimentación complementaria', y); y+=6;
        const ls = pdf.splitTextToSize(txt, W-28);
        const bh = ls.length*5+10;
        pdf.setFillColor(...BLUE_LITE); pdf.roundedRect(10, y, W-20, bh, 2,2,'F');
        pdf.setTextColor(...DARK); pdf.setFontSize(8); pdf.setFont('helvetica','normal');
        pdf.text(ls, 14, y+6);
        y+=bh+6;
      }

      /* ── NOTAS ──────────────────────────────────── */
      seccion('Recomendaciones adicionales', y); y+=6;
      const nl = pdf.splitTextToSize(notas, W-28);
      const nh = nl.length*5+10;
      pdf.setFillColor(255,253,230); pdf.roundedRect(10, y, W-20, nh, 2,2,'F');
      pdf.setDrawColor(220,180,0); pdf.setLineWidth(0.3); pdf.roundedRect(10, y, W-20, nh, 2,2,'S');
      pdf.setTextColor(...DARK); pdf.setFontSize(8); pdf.setFont('helvetica','normal');
      pdf.text(nl, 14, y+6);

      /* ── FOOTER ─────────────────────────────────── */
      const pH = pdf.internal.pageSize.getHeight();
      pdf.setFillColor(...BLUE_LITE); pdf.rect(0, pH-12, W, 12, 'F');
      pdf.setDrawColor(...BLUE); pdf.setLineWidth(0.3); pdf.line(0, pH-12, W, pH-12);
      pdf.setTextColor(...GRAY); pdf.setFontSize(7); pdf.setFont('helvetica','italic');
      pdf.text('Este documento es de carácter orientativo. No reemplaza la consulta con el profesional de salud.', W/2, pH-5, {align:'center'});

      pdf.save(`Plan_${nombre.replace(/\\s+/g,'_')}.pdf`);
    }'''

    content = content[:start_idx] + new_function + content[end_idx:]

    with open('tp6-teoria.html', 'w', encoding='utf-8', newline='\n') as f:
        f.write(content)
    print("Done! Function replaced.")
    print(f"New file length: {len(content)} chars")
