const API_BASE = "http://127.0.0.1:8000";

let currentSymbol = "AAPL";
let chart = null;
let candleSeries = null;
let volumeSeries = null;
let latestData = [];
let resizeObserver = null;

const $ = (id) => document.getElementById(id);

/* =========================
   API
========================= */

async function api(path, options = {}) {
    const response = await fetch(`${API_BASE}${path}`, {
        ...options,
        headers: {
            ...(options.body ? { "Content-Type": "application/json" } : {}),
            ...(options.headers || {})
        }
    });

    if (!response.ok) {
        let message = `${response.status} ${response.statusText}`;

        try {
            const data = await response.json();

            if (data?.detail) {
                message =
                    typeof data.detail === "string"
                        ? data.detail
                        : JSON.stringify(data.detail);
            }
        } catch (_) {}

        throw new Error(message);
    }

    return response.json();
}

/* =========================
   STATUS
========================= */

function setStatus(message, type = "") {
    const el = $("status");

    if (!el) return;

    el.textContent = message;
    el.className = type ? `status ${type}` : "status";
}

/* =========================
   FORMATTING
========================= */

function formatPrice(value) {
    const number = Number(value);

    if (!Number.isFinite(number)) {
        return "--";
    }

    return number.toLocaleString("en-US", {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
}

function formatUSD(value) {
    const number = Number(value);

    if (!Number.isFinite(number)) {
        return "--";
    }

    return `$${formatPrice(number)}`;
}

function formatPercent(value) {
    const number = Number(value);

    if (!Number.isFinite(number)) {
        return "--";
    }

    return `${number.toFixed(2)}%`;
}

/* =========================
   DATA NORMALIZATION
========================= */

function timestampToSeconds(timestamp) {
    if (!timestamp) return null;

    const date = new Date(timestamp);

    if (Number.isNaN(date.getTime())) {
        return null;
    }

    return Math.floor(date.getTime() / 1000);
}

function normalizeRows(rows) {
    if (!Array.isArray(rows)) {
        return [];
    }

    const cleaned = rows
        .map((row) => {
            const timestamp =
                row.timestamp ??
                row.date ??
                row.datetime ??
                row.time;

            const time = timestampToSeconds(timestamp);

            return {
                timestamp,
                time,
                open: Number(row.open),
                high: Number(row.high),
                low: Number(row.low),
                close: Number(row.close),
                volume: Number(row.volume ?? 0)
            };
        })
        .filter((row) => {
            return (
                Number.isFinite(row.time) &&
                Number.isFinite(row.open) &&
                Number.isFinite(row.high) &&
                Number.isFinite(row.low) &&
                Number.isFinite(row.close)
            );
        })
        .sort((a, b) => a.time - b.time);

    const unique = [];
    const seen = new Set();

    for (const row of cleaned) {
        if (seen.has(row.time)) {
            continue;
        }

        seen.add(row.time);
        unique.push(row);
    }

    return unique;
}

/* =========================
   INDICATORS
========================= */

function calculateSMA(data, period = 20) {
    if (data.length < period) {
        return null;
    }

    const values = data.slice(-period).map((x) => x.close);

    return (
        values.reduce((sum, value) => sum + value, 0) /
        period
    );
}

function calculateEMA(data, period = 20) {
    if (data.length < period) {
        return null;
    }

    const multiplier = 2 / (period + 1);

    let ema =
        data
            .slice(0, period)
            .reduce((sum, x) => sum + x.close, 0) /
        period;

    for (let i = period; i < data.length; i++) {
        ema = (data[i].close - ema) * multiplier + ema;
    }

    return ema;
}

function calculateRSI(data, period = 14) {
    if (data.length <= period) {
        return null;
    }

    let gains = 0;
    let losses = 0;

    const start = data.length - period;

    for (let i = start; i < data.length; i++) {
        const change = data[i].close - data[i - 1].close;

        if (change >= 0) {
            gains += change;
        } else {
            losses += Math.abs(change);
        }
    }

    if (losses === 0) {
        return 100;
    }

    const averageGain = gains / period;
    const averageLoss = losses / period;

    const rs = averageGain / averageLoss;

    return 100 - 100 / (1 + rs);
}

function calculateMACD(data) {
    if (data.length < 26) {
        return null;
    }

    const ema12 = calculateEMA(data, 12);
    const ema26 = calculateEMA(data, 26);

    if (ema12 === null || ema26 === null) {
        return null;
    }

    return ema12 - ema26;
}

function updateIndicators(data) {
    const sma = calculateSMA(data, 20);
    const ema = calculateEMA(data, 20);
    const rsi = calculateRSI(data, 14);
    const macd = calculateMACD(data);

    if ($("ind-sma")) {
        $("ind-sma").textContent =
            sma === null ? "--" : formatUSD(sma);
    }

    if ($("ind-ema")) {
        $("ind-ema").textContent =
            ema === null ? "--" : formatUSD(ema);
    }

    if ($("ind-rsi")) {
        $("ind-rsi").textContent =
            rsi === null ? "--" : rsi.toFixed(2);
    }

    if ($("ind-macd")) {
        $("ind-macd").textContent =
            macd === null ? "--" : macd.toFixed(4);
    }

    if ($("metricRsi")) {
        $("metricRsi").textContent =
            rsi === null ? "--" : rsi.toFixed(2);
    }

    if ($("metricMacd")) {
        $("metricMacd").textContent =
            macd === null ? "--" : macd.toFixed(4);
    }
}

/* =========================
   MARKET INFO
========================= */

function updateMarketInfo(data) {
    if (!data.length) {
        return;
    }

    const latest = data[data.length - 1];

    const previous =
        data.length > 1
            ? data[data.length - 2]
            : latest;

    const change = latest.close - previous.close;

    const changePercent =
        previous.close !== 0
            ? (change / previous.close) * 100
            : 0;

    if ($("marketSymbol")) {
        $("marketSymbol").textContent = currentSymbol;
    }

    if ($("lastPrice")) {
        $("lastPrice").textContent =
            formatUSD(latest.close);
    }

    if ($("priceChange")) {
        $("priceChange").textContent =
            `${change >= 0 ? "+" : "-"}$${formatPrice(
                Math.abs(change)
            )} (${change >= 0 ? "+" : ""}${formatPercent(
                changePercent
            )})`;
    }

    if ($("metricPrice")) {
        $("metricPrice").textContent =
            formatUSD(latest.close);
    }

    if ($("rightSymbol")) {
        $("rightSymbol").textContent =
            currentSymbol;
    }

    if ($("rightPrice")) {
        $("rightPrice").textContent =
            formatUSD(latest.close);
    }

    if ($("rightVolume")) {
        $("rightVolume").textContent =
            formatPrice(latest.volume);
    }
}

/* =========================
   CHART CREATION
========================= */

function createChart() {
    const container = $("priceChart");

    if (!container) {
        console.error("priceChart element not found.");
        return false;
    }

    if (typeof LightweightCharts === "undefined") {
        container.innerHTML = `
            <div style="
                height:100%;
                min-height:480px;
                display:flex;
                align-items:center;
                justify-content:center;
                color:#8b95a7;
                background:#0b0f14;
                font-size:14px;
            ">
                Lightweight Charts failed to load.
            </div>
        `;

        console.error("LightweightCharts is undefined.");

        return false;
    }

    if (chart) {
        try {
            chart.remove();
        } catch (_) {}

        chart = null;
        candleSeries = null;
        volumeSeries = null;
    }

    container.innerHTML = "";

    const width = Math.max(container.clientWidth, 300);
    const height = Math.max(container.clientHeight, 480);

    chart = LightweightCharts.createChart(
        container,
        {
            width,
            height,

            layout: {
                background: {
                    type: "solid",
                    color: "#0b0f14"
                },

                textColor: "#aab4c3"
            },

            grid: {
                vertLines: {
                    color: "#171d25"
                },

                horzLines: {
                    color: "#171d25"
                }
            },

            crosshair: {
                mode:
                    LightweightCharts.CrosshairMode
                        ? LightweightCharts.CrosshairMode.Normal
                        : 0
            },

            rightPriceScale: {
                borderColor: "#252d38",

                scaleMargins: {
                    top: 0.08,
                    bottom: 0.20
                }
            },

            timeScale: {
                borderColor: "#252d38",
                timeVisible: true,
                secondsVisible: false,
                rightOffset: 5,
                barSpacing: 7,
                minBarSpacing: 1
            },

            handleScroll: {
                mouseWheel: true,
                pressedMouseMove: true,
                horzTouchDrag: true,
                vertTouchDrag: true
            },

            handleScale: {
                mouseWheel: true,
                pinch: true,
                axisPressedMouseMove: true
            }
        }
    );

    candleSeries =
        chart.addCandlestickSeries({
            upColor: "#1683ff",
            downColor: "#e05260",

            borderUpColor: "#1683ff",
            borderDownColor: "#e05260",

            wickUpColor: "#1683ff",
            wickDownColor: "#e05260",

            priceLineVisible: true,

            lastValueVisible: true
        });

    volumeSeries =
        chart.addHistogramSeries({
            priceFormat: {
                type: "volume"
            },

            priceScaleId: "volume",

            lastValueVisible: false
        });

    volumeSeries
        .priceScale()
        .applyOptions({
            scaleMargins: {
                top: 0.82,
                bottom: 0
            }
        });

    if (resizeObserver) {
        resizeObserver.disconnect();
    }

    resizeObserver = new ResizeObserver(() => {
        resizeChart();
    });

    resizeObserver.observe(container);

    return true;
}

/* =========================
   RESIZE
========================= */

function resizeChart() {
    if (!chart) {
        return;
    }

    const container = $("priceChart");

    if (!container) {
        return;
    }

    const width = Math.max(container.clientWidth, 300);
    const height = Math.max(container.clientHeight, 480);

    try {
        chart.resize(width, height);
    } catch (_) {
        chart.applyOptions({
            width,
            height
        });
    }
}

/* =========================
   RENDER CANDLES
========================= */

function renderChart(data) {
    if (!Array.isArray(data) || !data.length) {
        console.error("renderChart: no data");
        return;
    }

    if (!chart || !candleSeries || !volumeSeries) {
        const created = createChart();

        if (!created) {
            return;
        }
    }

    const candles = [];
    const volumes = [];

    let previousTime = null;

    for (const row of data) {
        const time = Number(row.time);

        if (!Number.isFinite(time)) {
            continue;
        }

        if (
            previousTime !== null &&
            time <= previousTime
        ) {
            continue;
        }

        previousTime = time;

        candles.push({
            time,
            open: row.open,
            high: row.high,
            low: row.low,
            close: row.close
        });

        volumes.push({
            time,
            value:
                Number.isFinite(row.volume)
                    ? row.volume
                    : 0,

            color:
                row.close >= row.open
                    ? "#1683ff"
                    : "#e05260"
        });
    }

    if (!candles.length) {
        console.error(
            "No valid candles after normalization."
        );

        setStatus(
            "Chart data contained no valid candles.",
            "error"
        );

        return;
    }

    try {
        candleSeries.setData(candles);
        volumeSeries.setData(volumes);

        chart.timeScale().fitContent();
        chart.timeScale().scrollToRealTime();

        console.log(
            `Rendered ${candles.length} candles.`
        );

    } catch (error) {
        console.error(
            "Chart rendering failed:",
            error
        );

        setStatus(
            `Chart rendering error: ${error.message}`,
            "error"
        );
    }
}

/* =========================
   LOAD MARKET DATA
========================= */

async function loadHistoricalData(symbol) {
    symbol =
        String(symbol || "")
            .toUpperCase()
            .trim();

    if (!symbol) {
        setStatus(
            "Enter a market symbol.",
            "error"
        );

        return;
    }

    currentSymbol = symbol;

    setStatus(`Loading ${symbol}...`);

    let history = [];

    try {
        history =
            await api(
                `/api/data/history/${encodeURIComponent(
                    symbol
                )}`
            );
    } catch (historyError) {
        console.warn(
            "History request failed:",
            historyError.message
        );
    }

    let data = normalizeRows(history);

    if (!data.length) {
        try {
            await api(
                `/api/data/ingest?symbol=${encodeURIComponent(
                    symbol
                )}&start=2026-01-01&end=2026-09-05`
            );

            history =
                await api(
                    `/api/data/history/${encodeURIComponent(
                        symbol
                    )}`
                );

            data = normalizeRows(history);

        } catch (ingestError) {
            console.error(
                "Ingest failed:",
                ingestError
            );

            setStatus(
                `Could not retrieve ${symbol} data: ${ingestError.message}`,
                "error"
            );

            return;
        }
    }

    if (!data.length) {
        setStatus(
            `No market data available for ${symbol}.`,
            "error"
        );

        return;
    }

    latestData = data;

    updateMarketInfo(data);
    updateIndicators(data);

    if (
        !chart ||
        !candleSeries ||
        !volumeSeries
    ) {
        createChart();
    }

    renderChart(data);

    setStatus(
        `${symbol} • ${data.length} candles loaded`,
        "success"
    );

    loadModelPrediction();
}

/* =========================
   AI MODEL
========================= */

async function loadModelPrediction() {
    if (!currentSymbol) {
        return;
    }

    try {
        const result =
            await api(
                `/api/model/estimate/${encodeURIComponent(
                    currentSymbol
                )}?horizon=5`
            );

        let probability =
            result?.estimated_probability_up ??
            result?.probability ??
            result?.proba ??
            result?.prediction_probability ??
            result?.confidence;

        if (
            probability !== null &&
            probability !== undefined
        ) {
            probability = Number(probability);

            if (Number.isFinite(probability)) {
                if (probability <= 1) {
                    probability *= 100;
                }

                if ($("modelProba")) {
                    $("modelProba")
                        .textContent =
                        `${probability.toFixed(1)}%`;
                }

                if ($("metricProbability")) {
                    $("metricProbability")
                        .textContent =
                        `${probability.toFixed(1)}%`;
                }
            }
        }

        const diagnostics =
            result?.model_diagnostics;

        let message =
            result?.message ||
            result?.diagnostics ||
            "Model prediction received.";

        if (diagnostics) {
            const trainAccuracy =
                Number(diagnostics.train_accuracy);

            const testAccuracy =
                Number(diagnostics.test_accuracy);

            const testAuc =
                Number(diagnostics.test_auc);

            if (
                Number.isFinite(trainAccuracy) &&
                Number.isFinite(testAccuracy) &&
                Number.isFinite(testAuc)
            ) {
                message =
                    `Train accuracy: ${(trainAccuracy * 100).toFixed(1)}% • ` +
                    `Test accuracy: ${(testAccuracy * 100).toFixed(1)}% • ` +
                    `Test AUC: ${testAuc.toFixed(3)}`;
            }
        }

        if ($("modelDiagnostics")) {
            $("modelDiagnostics")
                .textContent =
                message;
        }

        if ($("modelDiagnosticsBottom")) {
            $("modelDiagnosticsBottom")
                .textContent =
                message;
        }

    } catch (error) {
        console.warn(
            "Model prediction unavailable:",
            error.message
        );
    }
}

/* =========================
   AI INTERPRETATION
========================= */

async function interpretMarket() {
    const output = $("interpretation");

    if (!output) {
        return;
    }

    output.textContent =
        "Analyzing current market structure...";

    try {
        const result =
            await api(
                `/api/llm/interpret?symbol=${encodeURIComponent(
                    currentSymbol
                )}`
            );

        output.textContent =
            result?.interpretation ||
            result?.message ||
            result?.analysis ||
            "No interpretation returned.";

    } catch (error) {
        output.textContent =
            `AI interpretation unavailable: ${error.message}`;
    }
}

/* =========================
   BACKTEST
========================= */

async function runBacktest() {
    const output = $("backtestResult");

    if (!output) {
        return;
    }

    output.textContent =
        "Running backtest...";

    const strategy =
        $("strategySelect")?.value ||
        "default";

    try {
        const result =
            await api(
                `/api/backtest/run?symbol=${encodeURIComponent(
                    currentSymbol
                )}&strategy=${encodeURIComponent(
                    strategy
                )}`
            );

        output.textContent =
            JSON.stringify(
                result,
                null,
                2
            );

    } catch (error) {
        output.textContent =
            `Backtest error: ${error.message}`;
    }
}

/* =========================
   PAPER TRADING
========================= */

async function placePaperOrder() {
    const side =
        $("orderSide")?.value ||
        "buy";

    const quantity =
        Number(
            $("orderQty")?.value || 1
        );

    if (
        !Number.isFinite(quantity) ||
        quantity <= 0
    ) {
        alert(
            "Enter a valid quantity."
        );

        return;
    }

    try {
        const result =
            await api(
                "/api/paper/order",
                {
                    method: "POST",

                    body:
                        JSON.stringify({
                            symbol:
                                currentSymbol,

                            side,

                            quantity
                        })
                }
            );

        if ($("portfolio")) {
            $("portfolio")
                .textContent =
                JSON.stringify(
                    result,
                    null,
                    2
                );
        }

    } catch (error) {
        if ($("portfolio")) {
            $("portfolio")
                .textContent =
                `Paper order error: ${error.message}`;
        }
    }
}

/* =========================
   EVENTS
========================= */

function setupEvents() {
    const loadBtn = $("loadBtn");

    if (loadBtn) {
        loadBtn.addEventListener(
            "click",
            () => {
                loadHistoricalData(
                    $("symbolInput")?.value ||
                    "AAPL"
                );
            }
        );
    }

    const symbolInput =
        $("symbolInput");

    if (symbolInput) {
        symbolInput.addEventListener(
            "keydown",
            (event) => {
                if (event.key === "Enter") {
                    loadHistoricalData(
                        symbolInput.value ||
                        "AAPL"
                    );
                }
            }
        );
    }

    const interpretBtn =
        $("interpretBtn");

    if (interpretBtn) {
        interpretBtn.addEventListener(
            "click",
            interpretMarket
        );
    }

    const backtestBtn =
        $("runBacktestBtn");

    if (backtestBtn) {
        backtestBtn.addEventListener(
            "click",
            runBacktest
        );
    }

    const orderBtn =
        $("placeOrderBtn");

    if (orderBtn) {
        orderBtn.addEventListener(
            "click",
            placePaperOrder
        );
    }
}

/* =========================
   START APPLICATION
========================= */

document.addEventListener(
    "DOMContentLoaded",
    () => {
        setupEvents();

        createChart();

        if ($("symbolInput")) {
            $("symbolInput")
                .value =
                "AAPL";
        }

        loadHistoricalData("AAPL");
    }
);