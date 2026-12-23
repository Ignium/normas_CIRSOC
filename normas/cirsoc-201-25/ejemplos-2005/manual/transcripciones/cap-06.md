=== p113U1
{{IMG}}

*Descripción de la figura:* diagrama de flujo. Los números entre paréntesis son los artículos del CIRSOC 201-2005 que indica el original.

1. ¿Pórtico desplazable? (10.11.4). Si: ir a 2. No: ir a 4.
2. ¿k ℓ_u / r < 22? (10.13.2). Si: se permite despreciar los efectos de esbeltez. No: ir a 3.
3. ¿22 ≤ k ℓ_u / r ≤ 100? (10.11.5). Si: se permite utilizar métodos aproximados. No: análisis P-Δ (\*\*).
4. ¿k ℓ_u / r ≤ 34 – 12 (M_1/M_2) (\*)? (10.12.2). Si: se permite despreciar los efectos de esbeltez. No: ir a 5.
5. ¿100 ≥ k ℓ_u / r > 34 – 12 (M_1/M_2) (\*)? (10.11.5). Si: se permite utilizar métodos aproximados. No: análisis P-Δ (\*\*).

=== p114U1
{{IMG}}

*Descripción de la figura:* longitud sin apoyo lateral ℓ_u en cuatro casos. En todos se mide desde la cara superior del elemento de abajo hasta la cara inferior del ensanche o elemento de arriba:

- con capitel, hasta la base del capitel;
- con viga de altura variable, hasta la cara inferior de la viga en la columna;
- con ensanche recto de la columna, hasta el fondo del ensanche;
- con ábaco o ménsula de un lado, hasta su cara inferior.

=== p116U1
| Elemento | Módulo de elasticidad | Momento de inercia | Área |
|---|---|---|---|
| Vigas | Según el artículo 8.5.1 del Reglamento | 0,35 I_g | 1,0 A_g |
| Columnas | Según el artículo 8.5.1 del Reglamento | 0,70 I_g | 1,0 A_g |
| Tabiques no fisurados | Según el artículo 8.5.1 del Reglamento | 0,70 I_g | 1,0 A_g |
| Tabiques fisurados | Según el artículo 8.5.1 del Reglamento | 0,35 I_g | 1,0 A_g |
| Placas y losas planas | Según el artículo 8.5.1 del Reglamento | 0,25 I_g | 1,0 A_g |

Cuando actúen cargas horizontales de larga duración (p.e. empujes) o cuando se efectúe las verificaciones de estabilidad, los momentos de inercia anteriores deben dividirse por el factor (1 + β_d) donde:

β_d = máxima carga axial permanente calculada para cargas mayoradas / máxima carga axial total calculada para cargas mayoradas asociada a la combinación de cargas estudiada

=== p117U51
$$ EI = \begin{cases} (0{,}2 \, E_c \, I_g + E_s \, I_{se}) / (1 + \beta_d) \\ \text{ó} \\ 0{,}4 \, E_c \, I_g / (1 + \beta_d) \end{cases} $$

=== p119U1
{{IMG}}

*Descripción de la figura:* columna entre dos niveles, vista en dos planos.

- Plano x-z: vigas a ambos lados en los dos niveles; longitud sin apoyo lateral ℓ_u = 3,20 m.
- Plano y-z: vigas a ambos lados en los dos niveles; longitud sin apoyo lateral ℓ_u = 3,00 m.

=== p122U1
{{IMG}}

*Descripción de la figura:* columna de borde entre dos niveles, vista en dos planos.

- Plano x-z: vigas a ambos lados en los dos niveles; longitud sin apoyo lateral ℓ_u = 3,35 m.
- Plano y-z: viga de un solo lado en los dos niveles; longitud sin apoyo lateral ℓ_u = 3,35 m.
