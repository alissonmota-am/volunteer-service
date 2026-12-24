"""Telemetria OpenTelemetry do volunteer-service: logs, metricas e traces.

Tudo e enviado ao OpenTelemetry Collector por OTLP/HTTP. So ativa quando
OTEL_EXPORTER_OTLP_ENDPOINT esta definida; sem ela o servico funciona como antes
(logs so no stdout). O nome do servico e os atributos do recurso vem de
OTEL_SERVICE_NAME e OTEL_RESOURCE_ATTRIBUTES.
"""
import logging
import os

log = logging.getLogger(__name__)


def setup_telemetry(app):
    """Configura os tres sinais e instrumenta o Flask e o boto3 (chamadas ao DynamoDB).

    Precisa ser chamada depois de criar o app Flask e antes de o boto3 (chamadas ao DynamoDB) ser usado.
    """
    if not os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT"):
        return
    try:
        from opentelemetry import metrics, trace
        from opentelemetry._logs import set_logger_provider
        from opentelemetry.exporter.otlp.proto.http._log_exporter import OTLPLogExporter
        from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter
        from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
        from opentelemetry.instrumentation.flask import FlaskInstrumentor
        from opentelemetry.instrumentation.botocore import BotocoreInstrumentor
        from opentelemetry.sdk._logs import LoggerProvider, LoggingHandler
        from opentelemetry.sdk._logs.export import BatchLogRecordProcessor
        from opentelemetry.sdk.metrics import MeterProvider
        from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
        from opentelemetry.sdk.resources import Resource
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import BatchSpanProcessor

        resource = Resource.create()

        # Traces
        tracer_provider = TracerProvider(resource=resource)
        tracer_provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter()))
        trace.set_tracer_provider(tracer_provider)

        # Metricas (enviadas a cada 60 s por padrao)
        reader = PeriodicExportingMetricReader(OTLPMetricExporter())
        metrics.set_meter_provider(MeterProvider(resource=resource, metric_readers=[reader]))

        # Logs: o handler entra no logging padrao; com um span ativo, o log leva o trace_id
        logger_provider = LoggerProvider(resource=resource)
        logger_provider.add_log_record_processor(BatchLogRecordProcessor(OTLPLogExporter()))
        set_logger_provider(logger_provider)
        logging.getLogger().addHandler(LoggingHandler(level=logging.INFO, logger_provider=logger_provider))

        # Spans e metricas HTTP de cada requisicao. O /health fica de fora: os probes
        # do Kubernetes o chamam a cada poucos segundos e so gerariam ruido.
        FlaskInstrumentor().instrument_app(app, excluded_urls="health")
        # Span de cada chamada feita por o boto3 (chamadas ao DynamoDB)
        BotocoreInstrumentor().instrument()

        log.info("Telemetria OpenTelemetry ativada (logs, metricas e traces).")
    except Exception as e:
        log.warning(f"Nao foi possivel ativar a telemetria OpenTelemetry: {e}")
