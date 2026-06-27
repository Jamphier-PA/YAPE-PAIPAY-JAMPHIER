# YAPE-PAIPAY-JAMPHIER
EVALUACIÓN PARCIAL — BIG DATA - PROYECTO YAPE

Descripción

Este proyecto presenta el diseño e implementación de una arquitectura de datos para una plataforma de pagos digitales inspirada en Yape, aplicando tecnologías de Big Data, bases de datos SQL/NoSQL y herramientas de procesamiento distribuido. La solución integra componentes transaccionales, almacenamiento documental, análisis de grandes volúmenes de datos y visualización de indicadores, permitiendo gestionar información de manera segura, escalable y eficiente.

Como parte del desarrollo se implementó una arquitectura basada en el enfoque Medallion (Bronze, Silver y Gold) utilizando Apache Spark en Databricks para el procesamiento y transformación de datos. Asimismo, se empleó MongoDB Atlas para el almacenamiento de información documental de comerciantes, se ejecutaron consultas y Aggregation Pipelines para el análisis de datos, y se configuró MongoDB en Docker para validar un entorno local de desarrollo.

Objetivo

Diseñar e implementar una arquitectura de datos moderna que permita soportar las operaciones de una plataforma de pagos digitales mediante el uso de tecnologías especializadas para el procesamiento transaccional, almacenamiento de datos, análisis masivo y generación de información para la toma de decisiones.

Los objetivos específicos del proyecto fueron:

Diseñar una arquitectura de datos escalable para una plataforma de pagos digitales.
Implementar el procesamiento de datos mediante la arquitectura Medallion (Bronze, Silver y Gold).
Aplicar técnicas de limpieza, transformación y análisis de datos utilizando Apache Spark.
Implementar bases de datos documentales con MongoDB Atlas para el almacenamiento flexible de información.
Ejecutar consultas y Aggregation Pipelines en MongoDB para el análisis de comerciantes.
Configurar un entorno local con MongoDB utilizando Docker.
Analizar la aplicación de los modelos ACID, BASE y el Teorema CAP en diferentes componentes de la arquitectura.
Generar indicadores analíticos que apoyen la toma de decisiones mediante Databricks SQL.
Tecnologías utilizadas
Python – Desarrollo de scripts y procesamiento de datos.
Apache Spark – Transformación y análisis distribuido de grandes volúmenes de información.
Databricks Community Edition – Desarrollo del pipeline de datos y procesamiento mediante la arquitectura Medallion.
Spark SQL – Consultas analíticas para la generación de indicadores.
MongoDB Atlas – Base de datos documental para el almacenamiento de comerciantes.
PyMongo – Conexión e interacción con MongoDB desde Python.
MongoDB Aggregation Framework – Procesamiento y análisis de datos mediante pipelines.
Docker Desktop – Implementación de un entorno local con MongoDB.
MongoDB 7.0 – Base de datos documental para pruebas locales.
Git y GitHub – Control de versiones y gestión del proyecto.
Arquitectura implementada

La solución se encuentra organizada en cuatro componentes principales:

Capa Transaccional: Gestión de operaciones y datos generados por la aplicación.
Capa de Procesamiento: Transformación y limpieza de datos mediante Apache Spark en Databricks siguiendo el modelo Medallion (Bronze, Silver y Gold).
Capa de Almacenamiento: Gestión de información documental utilizando MongoDB Atlas y MongoDB Docker para entornos locales.
Capa Analítica: Generación de consultas, indicadores y reportes mediante Spark SQL y Aggregation Pipelines.