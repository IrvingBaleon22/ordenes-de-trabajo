# TODO - Implementación de Control de Horas Programadas y por Área

## ✅ Completado

### 1. Vistas Implementadas
- ✅ `actualizar_horas_programadas`: Vista exclusiva para técnicos para actualizar horas programadas totales
- ✅ `actualizar_horas_area`: Vista para actualizar horas programadas por área específica

### 2. URLs Agregadas
- ✅ `actualizar_horas_programadas/` - Para actualizar horas totales programadas
- ✅ `actualizar_horas_area/` - Para actualizar horas por área

### 3. Lógica de Vista de Detalle Actualizada
- ✅ Cálculo de datos de horas por área en `orden_trabajo_detail`
- ✅ Agregado contexto `areas_horas_data` con:
  - Lista de áreas únicas de las actividades
  - Horas programadas por área (por defecto 0, puede expandirse)
  - Horas acumuladas (suma de actividades por área)
  - Total de horas programadas

### 4. Template Actualizado
- ✅ Sección "Control por Áreas" en `orden_trabajo_detail.html`
- ✅ Tabla que muestra:
  - ÁREAS
  - PROG (Horas Programadas)
  - ACUM (Horas Acumuladas)
  - % AVANCE
  - Acciones (botón para actualizar horas por área)
- ✅ Modal "Actualizar Horas por Área" implementado
- ✅ Modal "Actualizar Horas Programadas" ya existía

### 5. Formularios
- ✅ `HorasProgramadasForm` ya existía en `forms.py`

### 6. Templates
- ✅ `orden_trabajo_horas_programadas.html` ya existía
- ✅ Template de detalle actualizado con nueva funcionalidad

### 7. Modelo
- ✅ Campo `horas_programadas` existe en `OrdenTrabajo`
- ✅ Campo `horas_utilizadas` existe en `OrdenTrabajo`

## 🔄 Próximos Pasos (Opcionales)

### Mejoras Futuras
1. **Tabla de Horas Programadas por Área**: Crear un modelo separado para almacenar horas programadas específicas por área
2. **Validaciones**: Agregar validaciones para asegurar que las horas programadas sean razonables
3. **Historial**: Registrar cambios en horas programadas
4. **Notificaciones**: Alertas cuando se excedan las horas programadas
5. **Reportes**: Generar reportes de eficiencia por área

## 🧪 Testing

Para probar la funcionalidad:
1. Ir a una orden de trabajo existente
2. Verificar que aparezca la sección "Control por Áreas"
3. Hacer clic en "Actualizar Horas Prog." para cambiar horas totales
4. Hacer clic en el botón de editar en la tabla de áreas para actualizar horas por área
5. Verificar que los cálculos de porcentaje se actualicen correctamente

## 📋 Notas Técnicas

- La vista `actualizar_horas_programadas` solo permite al técnico asignado modificar las horas
- Las horas por área actualmente usan valores por defecto (0) ya que no hay tabla separada
- El cálculo de horas acumuladas suma todas las actividades de cada área
- Los porcentajes se calculan como (acumuladas / programadas) * 100 cuando programadas > 0
