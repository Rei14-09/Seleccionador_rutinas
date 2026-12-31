from collections.abc import Callable, Sequence
import tkinter as tk
from tkinter import messagebox, ttk

from seleccionador_rutinas_app.algoritmo.primera_generacion import (
    generar_primera_generacion,
)


_FINALIDADES = {
    "Bajar de peso": "bajar_peso",
    "Fuerza": "fuerza",
    "Hipertrofia": "hipertrofia",
    "Resistencia": "resistencia",
}
_GRUPOS_MUSCULARES = (
    ("Pecho", "pecho"),
    ("Espalda", "espalda"),
    ("Pierna", "pierna"),
    ("Hombro", "hombro"),
    ("Brazos y gemelos", "brazos_y_gemelos"),
)


def formatear_rutina(rutina: dict[str, dict]) -> str:
    if not rutina:
        return "No se seleccionaron ejercicios."

    lineas = []
    for grupo, ejercicio in rutina.items():
        nombre, detalles = next(iter(ejercicio.items()))
        descanso = detalles["descanso_min"]
        descanso_texto = (
            f"{descanso:g}" if isinstance(descanso, (int, float)) else str(descanso)
        )
        lineas.extend(
            (
                f"{grupo.replace('_', ' ').title()}: {nombre}",
                f"  {detalles['series']} series x {detalles['reps']} repeticiones",
                f"  {descanso_texto} min de descanso",
            )
        )

        musculos = detalles.get("musculos_trabajados", [])
        if musculos:
            lineas.append(f"  Músculos: {', '.join(musculos)}")

        equipamiento = detalles.get("equipamiento", [])
        if equipamiento:
            lineas.append(f"  Equipamiento: {', '.join(equipamiento)}")

        lineas.append("")

    return "\n".join(lineas).rstrip()


class MenuRutinas:
    def __init__(
        self,
        root: tk.Tk,
        generador: Callable[[str, Sequence[str]], dict[str, dict]] = (
            generar_primera_generacion
        ),
    ) -> None:
        self.root = root
        self.generador = generador
        self.finalidad = tk.StringVar(value="Fuerza")
        self.grupos = {
            grupo: tk.BooleanVar(value=True)
            for _, grupo in _GRUPOS_MUSCULARES
        }

        self.root.title("Seleccionador de rutinas")
        self.root.minsize(540, 560)

        contenido = ttk.Frame(self.root, padding=20)
        contenido.grid(row=0, column=0, sticky="nsew")
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        contenido.columnconfigure(0, weight=1)
        contenido.rowconfigure(4, weight=1)

        ttk.Label(
            contenido,
            text="Crea tu rutina",
            font=("Segoe UI", 18, "bold"),
        ).grid(row=0, column=0, sticky="w")
        ttk.Label(
            contenido,
            text="Elige una finalidad y los grupos musculares que quieres entrenar.",
        ).grid(row=1, column=0, sticky="w", pady=(4, 16))

        ttk.Label(contenido, text="Finalidad").grid(row=2, column=0, sticky="w")
        ttk.Combobox(
            contenido,
            textvariable=self.finalidad,
            values=tuple(_FINALIDADES),
            state="readonly",
        ).grid(row=3, column=0, sticky="ew", pady=(4, 12))

        grupos_frame = ttk.LabelFrame(
            contenido,
            text="Grupos musculares",
            padding=10,
        )
        grupos_frame.grid(row=4, column=0, sticky="new")
        for fila, (etiqueta, grupo) in enumerate(_GRUPOS_MUSCULARES):
            ttk.Checkbutton(
                grupos_frame,
                text=etiqueta,
                variable=self.grupos[grupo],
            ).grid(row=fila // 3, column=fila % 3, sticky="w", padx=8, pady=4)

        ttk.Button(
            contenido,
            text="Generar rutina",
            command=self._generar_rutina,
        ).grid(row=5, column=0, sticky="ew", pady=(12, 8))

        salida_frame = ttk.LabelFrame(contenido, text="Tu rutina", padding=8)
        salida_frame.grid(row=6, column=0, sticky="nsew")
        salida_frame.columnconfigure(0, weight=1)
        salida_frame.rowconfigure(0, weight=1)
        contenido.rowconfigure(6, weight=1)

        self.salida = tk.Text(
            salida_frame,
            height=12,
            wrap="word",
            state="disabled",
            font=("Segoe UI", 10),
        )
        barra_desplazamiento = ttk.Scrollbar(
            salida_frame,
            orient="vertical",
            command=self.salida.yview,
        )
        self.salida.configure(yscrollcommand=barra_desplazamiento.set)
        self.salida.grid(row=0, column=0, sticky="nsew")
        barra_desplazamiento.grid(row=0, column=1, sticky="ns")

    def _generar_rutina(self) -> None:
        grupos_seleccionados = [
            grupo for grupo, variable in self.grupos.items() if variable.get()
        ]
        if not grupos_seleccionados:
            messagebox.showwarning(
                "Falta seleccionar grupos",
                "Selecciona al menos un grupo muscular.",
                parent=self.root,
            )
            return

        finalidad = _FINALIDADES[self.finalidad.get()]
        try:
            rutina = self.generador(finalidad, grupos_seleccionados)
        except ValueError as error:
            messagebox.showerror(
                "No se pudo generar la rutina",
                str(error),
                parent=self.root,
            )
            return

        self.salida.configure(state="normal")
        self.salida.delete("1.0", tk.END)
        self.salida.insert("1.0", formatear_rutina(rutina))
        self.salida.configure(state="disabled")


def main() -> None:
    root = tk.Tk()
    MenuRutinas(root)
    root.mainloop()


if __name__ == "__main__":
    main()