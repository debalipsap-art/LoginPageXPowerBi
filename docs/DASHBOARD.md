# Dashboard implementation

[superstore.html](../templates/superstore.html) contains the interface, CSS and browser logic. The welcome link reaches this template through Flask. The separate preview branch expects supplied snapshots and a bundle. No current route provides them.

```mermaid
flowchart LR
    S[Selectors or saved view] --> U[update]
    U --> R[GET report-data]
    R --> A{Account valid?}
    A -->|No| L[Sign-in]
    A -->|Yes| M[Cached metrics]
    D[CSV in memory] --> M
    M --> J[JSON]
    J --> C[Cards and Plotly charts]
    C -->|Region or category click| S
```

| Tab | Cards | Charts |
|---|---|---|
| Sales Overview | Sales, profit, orders, margin | Calendar month, category share, region |
| Product & Category Analysis | Sales, profit, quantity, average discount | Top ten products, sub-category sales and profit |
| Customer & Regional Analysis | Customers, sales, average order value, shipping days | Shipping mode, segment share, region |

## Interaction details

`update()` reads the three selectors, marks the active tab and preset, then fetches all metrics. A sequence number discards stale successful responses. A 401 sends the browser to sign-in. On other failures an alert appears. Previous cards may remain visible, so retry before quoting figures.

`chart()` builds area, donut or bar displays using `Plotly.newPlot`. Old plots are purged before redrawing. Hover shows full labels and amounts. Click the same region or category again to clear that selection. Layout changes at 1,100 and 760 CSS pixels.

[Manual](USER_MANUAL.md) · [Calculations](DATA_ANALYSIS.md)

[Documentation index](INDEX.md)
