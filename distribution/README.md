# Reusable conversation kit

This kit adapts three existing worksheets for print in English, French and Spanish. It is for adult couples and contains no list of sexual activities. The explicit Yes/No/Maybe inventories elsewhere in this repository are not included.

## Files

- [English printable kit](couples-conversation-kit-en.pdf)
- [French printable kit](couples-conversation-kit-fr.pdf)
- [Spanish printable kit](couples-conversation-kit-es.pdf)
- Editable sources: [English](kit.en.json), [French](kit.fr.json), [Spanish](kit.es.json)

You may copy, adapt and redistribute these resources under the repository's [MIT License](../LICENSE). Keep the original copyright and full license notice. A link to the source project is welcome; a promotional backlink is not an extra condition of the MIT License. Do not imply professional endorsement or a partnership without agreement.

No email address or account is needed to use these static files. No worksheet answers are transmitted by the PDFs. They are conversation prompts, not therapy, a diagnosis or an instruction to carry out an activity.

## Source material

- [Couple intimacy check-in](../worksheets/couple-intimacy-check-in.md)
- [Desire alignment](../worksheets/desire-alignment.md)
- [Before talking about desire](../worksheets/before-talking-about-desire.md)

The English edition lightly adapts headings for print. The French and Latin American Spanish editions use the same questions. Each PDF includes the original MIT license as an embedded file named `LICENSE.txt`. The footer links back to these sources. These are paper worksheets; they do not reproduce the app's server-side matching or confidentiality behavior.

The optional link and QR code on the last page open the game homepage in the language of the worksheet. The URLs distinguish a link click (`utm_medium=pdf`) from a scan (`utm_medium=qr`). Neither contains personal data or answers.

## Rebuild

Install ReportLab and pypdf, then run `python3 scripts/build_distribution_pdfs.py`. Alternatively, run `uv run --with reportlab --with pypdf python scripts/build_distribution_pdfs.py`. The script uses Arial on macOS or DejaVu Sans on Linux; set PDF_FONT_REGULAR and PDF_FONT_BOLD to select other TTF fonts. Inspect every rendered page after changing the JSON sources. Check the clickable link and scan the 30 mm QR code on page three of each PDF. Keep the four-module white border clear.

## Publisher blurb

### English

Three free worksheets to help adult couples prepare a conversation, notice how intimacy feels, and explore what Maybe means. Write privately, share what you choose, and go at your own pace. Printable and reusable under the MIT License.

### Français

Trois feuilles gratuites pour préparer une conversation, faire le point sur votre intimité et préciser ce que signifie « Peut-être ». Écrivez pour vous, partagez ce que vous choisissez et avancez à votre rythme. Imprimables et réutilisables sous licence MIT.

### Español

Tres hojas gratuitas para conversar en pareja sobre la intimidad, preparar una charla y pensar en lo que significa «Quizás» para ti. Escribe a tu ritmo y comparte solo lo que quieras. Puedes imprimirlas y reutilizarlas con la licencia MIT.
