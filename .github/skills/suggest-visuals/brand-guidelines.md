# OutSystems Mermaid brand guidelines

## Color palette

| Token | Hex | Usage |
| --- | --- | --- |
| light-grey1 | #F5F6FA | Container/subgraph backgrounds (zones, clusters) |
| light-grey3 | #979CA2 | Text on connector/arrow labels |
| dark-grey | #686E76 | Arrow color, node borders (start, stop, process, decision, error), sequence autonumber circles |
| dark | #0A141E | Primary node text |
| white | #FFFFFF | Node fill (default), canvas background |

## Typography

* Connector label text: 14px — use HTML label syntax (see Edge / Arrow Rules)
* Subgraph / container title: 18px, weight 500 (medium), no wrap, 16px horizontal padding — use HTML span in the subgraph label:
  `subgraph ID["<span style='font-size:18px;font-weight:500;white-space:nowrap;padding:0 16px'>Title</span>"]`
* **Nested subgraphs for containment**: when a concept requires showing a containment hierarchy (e.g. Environment → Zone → Servers), **use nested subgraphs** — do not flatten or restructure away the containment. Instead, fix title visibility by always declaring at least one sibling node _before_ the inner subgraph in the code. Mermaid positions nodes in the order they appear; a sibling node declared first occupies space at the top of the outer container, leaving the outer title visible above it. If the inner subgraph is declared first it fills the container from top-to-bottom and the outer title is obscured.

  Correct pattern — sibling node declared first, **plus `direction TB` inside every nested subgraph** to prevent Mermaid from choosing a horizontal auto-layout for the subgraph's children:

  ```
  subgraph ENV["<span style='...'>OutSystems Environment</span>"]
      direction TB
      DC(Deployment Controller):::process
      subgraph ZONE["<span style='...'>Default Deployment Zone</span>"]
          direction TB
          LB(Load Balancer):::process
          S1(Front-end Server 1):::process
      end
  end
  DC --> LB
  LB --> S1
  ```

  Without `direction TB` inside the subgraphs, Mermaid places the sibling node and the inner subgraph side-by-side horizontally even in a `flowchart TB` diagram — which makes both titles hard to read. Adding `direction TB` forces a top-to-bottom stack within each subgraph container.
* Sequence diagram message labels: 14px — add `"messageFontSize": "14px"` to the sequence diagram init block `themeVariables`
* Sequence diagram notes (`Note over`, `Note left of`, `Note right of`): override Mermaid's default yellow background by adding `"noteBkgColor": "#F5F6FA"`, `"noteBorderColor": "#686E76"`, and `"noteTextColor": "#0A141E"` to the init block `themeVariables`
* Mindmap font sizes by depth — wrap each label in an HTML span:
    * Root node: 20px bold — `(("<b style='font-size:20px'>Label</b>"))`
    * Level 1 (direct branches): 18px — `["<span style='font-size:18px'>Label</span>"]`
    * Level 2 (sub-branches): 16px — `["<span style='font-size:16px'>Label</span>"]`
    * Level 3+: 14px — `["<span style='font-size:14px'>Label</span>"]`
  Set distinct branch colors via `cScale` variables in the mindmap init block — see Mindmap recipe. **Do NOT rely on Mermaid auto-coloring** when `primaryColor` is overridden; it does not produce distinct colors in that context.

## Negative constraints

* NO shading, gradients, texture, or photorealism
* NO 3D effects; maintain a flat, clean, vector-style aesthetic

---

## Standard init block

Use this at the top of EVERY diagram:

```
%%{init: {
  "theme": "base",
  "themeVariables": {
    "primaryColor": "#FFFFFF",
    "primaryTextColor": "#0A141E",
    "primaryBorderColor": "#686E76",
    "lineColor": "#686E76",
    "secondaryColor": "#F5F6FA",
    "tertiaryColor": "#F5F6FA",
    "edgeLabelBackground": "#FFFFFF",
    "clusterBkg": "#F5F6FA",
    "clusterBorder": "#686E76",
    "nodeBorder": "#686E76"
  },
  "flowchart": {
    "subGraphTitleMargin": {"top": 16, "bottom": 16}
  }
}}%%
```

---

## Node style classes (flowchart / graph)

Define these classDefs at the top of every flowchart:

```
classDef start      fill:#FFFFFF,stroke:#686E76,color:#0A141E
classDef stop       fill:#FFFFFF,stroke:#686E76,color:#0A141E
classDef process    fill:#FFFFFF,stroke:#686E76,color:#0A141E
classDef decision   fill:#FFFFFF,stroke:#686E76,color:#0A141E
classDef container  fill:#F5F6FA,stroke:#686E76,color:#0A141E
classDef error      fill:#FFFFFF,stroke:#686E76,color:#0A141E
```

Apply them with: `class NodeId className`

### Node shapes

Use rounded shapes for `process` nodes — write `NodeId(Label):::process` instead of `NodeId[Label]:::process`. This gives process nodes rounded corners consistently across all diagram types.

* `NodeId(Label)` — rounded rectangle, use for all `:::process` nodes
* `NodeId([Label])` — stadium / pill, use for `:::start` and `:::stop` nodes
* `NodeId{Label}` — diamond, use for `:::decision` nodes
* `NodeId[Label]` — sharp rectangle, reserved for external system or data-store nodes when a visual distinction is needed

### Semantic node classes

All node classes share the same neutral color; distinguish them by shape and class name, not color. Each class has a fixed semantic meaning — do not repurpose a class to indicate state:

| Class | When to use | When NOT to use |
| --- | --- | --- |
| `:::start` / `:::stop` | The literal entry or exit point of a process flow | Healthy or active component nodes in architecture diagrams |
| `:::error` | A failure or error outcome in a process flow (e.g. "Authentication failed", "Return 404") | Unavailable, inactive, or deprecated component nodes in architecture diagrams |
| `:::decision` | A branching decision point | Any non-branching node |
| `:::process` | All regular component, service, server, and step nodes — regardless of their operational state | — |

To show that a component is unavailable in an architecture diagram, use a dashed border or dashed arrows (`-.->`) and describe the state in a node label (e.g. `S2(Server 2 — offline):::process`) rather than changing the node color.

---

## Edge / arrow rules

* Default arrows: color `#686E76` (handled by `lineColor` in themeVariables)
* Request/action arrows: label text in `#979CA2`; add `%% request flow` comment for semantic clarity
* Response arrows: label text in `#979CA2`; add `%% response flow` comment
* Yes/No labels on decision branches: distinguish branches only by the `Yes`/`No` edge label text; target nodes use standard `:::process` styling, with no color-coding
* Connector label font size: 14px — wrap the label in an HTML span:
  `-->|"<span style='font-size:14px'>label text</span>"|`

### Cross-subgraph edge labels — avoid

When an arrow connects nodes in **different subgraphs** (e.g. Load Balancer → App Server, or Public Zone → Private Zone), the edge label renders at the midpoint of the arrow, which often coincides with the subgraph border and causes visual overlap.

**Rule: do not add text labels to edges that cross a subgraph boundary.**

If the relationship must be described, use one of these alternatives:

* Describe it in the surrounding prose instead of on the arrow
* Add a single-word label maximum (anything longer overlaps badly)
* Route the connection through an intermediate relay node placed _outside_ both subgraphs, and label that node instead of the edge

---

## Icons (flowchart and architecture-beta only)

Icons are on by default. They help the reader scan a diagram. Give each node the icon that best represents it, and leave a node without one only when no icon fits it.

### Where icons work

| Diagram type | Icons | How |
| --- | --- | --- |
| `flowchart` | ✅ Yes | Icon shape: `ID@{ icon: "mdi:server", label: "App server" }` |
| `architecture-beta` | ✅ Yes | `service app(mdi:server)[App server]` |
| `sequenceDiagram`, `mindmap`, `erDiagram` | ❌ No | Icons don't render, or add nothing. Don't add them. |

### Approved icons

Use only the icon packs the renderer registers: `mdi` (default), `fa6-solid`, and `logos`. Any other pack, or a name that doesn't exist in its pack, renders as a blue box with a question mark and raises no error, so **never write an icon name you haven't verified**.

**Verify every icon name before you use it.** Each pack has an index of its valid names, one per line, in the `icon-names/` folder next to this file: `icon-names/mdi.txt`, `icon-names/fa6-solid.txt`, and `icon-names/logos.txt`. Search for the exact name with Grep, matching the whole line (for example, pattern `^server$` in `icon-names/mdi.txt`).

* One match: use the name.
* No match: search for a close name (for example, pattern `database` to list the names that contain it) and use one the index returns.
* Still none that fits: leave the node without an icon. Never keep an unverified name.

These names are already verified and render in the docs renderer, so they need no search:

* `mdi`: `account`, `account-group`, `web`, `laptop`, `server`, `database`, `shield-lock`, `bell`, `email`, `cloud-outline`
* `fa6-solid`: `user`
* `logos` (product logos): `aws`, `aws-s3`, `aws-lambda`, `aws-rds`, `aws-ec2`, `aws-cloudfront`, `microsoft-azure`, `azure-icon`, `google-cloud`, `kubernetes`, `docker-icon`, `postgresql`, `mysql`, `mongodb-icon`, `redis`, `nodejs-icon`, `dotnet`, `github-icon`, `slack-icon`, `jira`, `figma`, `sap`, `salesforce`, `openai`, `okta`

The indexes list the canonical names of the `@iconify-json/mdi`, `@iconify-json/fa6-solid`, and `@iconify-json/logos` packs (aliases left out). A name added to a pack after the renderer's copy was built can still show a question mark, so prefer the verified names above when a diagram is important.

To regenerate an index after a pack update, write the sorted keys of the pack's `icons.json` `icons` object, one per line.

`logos` icons are multicolor product logos that keep their own colors and shapes, so they stand out against the grey `mdi` icons. Use one only for a node that is that exact product (for example, `logos:postgresql` for a PostgreSQL database), and use an `mdi` icon for generic nodes (for example, `mdi:database` for "Database"). Don't recolor a logo, and don't use one to stand for a different product.

### Icon node rules

* Write `ID@{ icon: "mdi:name", label: "Label" }`. Always include a non-empty `label`, because an icon-only node has no text for the reader.
* Don't set `form`. `form: circle` and `form: square` push labels out of line across nodes, and every `form` adds a white box behind the icon. Without `form`, labels stay aligned and the icon sits on the container color.
* Declare each node once, with its icon and label together. Redefining a node later with a second `@{ }` line gives conflicting icons and labels.
* Icon nodes ignore `classDef` fill and stroke, so they have no border. Plain nodes keep their `classDef` border, so a node without an icon next to icon nodes looks different. That is fine for the few nodes with no fitting icon, but if most nodes at one level have no icon, give that whole level none.
* Don't use Font Awesome labels (`fa:fa-user`). They need a Font Awesome stylesheet that the docs renderer doesn't load.
* The init block is still required. It sets the icon color to the OutSystems dark grey.
* Every icon is 48 px, in every diagram. A flowchart icon node is 48 px by default, so set no size. In `architecture-beta` the default is 80 px, so its init block always sets `"architecture": {"iconSize": 48}`, as in the recipe below. Never set `h`, `w`, or another `iconSize`: mixed sizes push labels out of line. Keep `architecture-beta` labels short (one or two words). A label wraps onto a second line once it is wider than 72 px, which is 1.5 times the icon size, so a label such as "App server" can take two lines. That is acceptable.

### Flowchart with icons

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#FFFFFF","primaryTextColor": "#0A141E","primaryBorderColor": "#686E76","lineColor": "#686E76","secondaryColor": "#F5F6FA","clusterBkg": "#F5F6FA","clusterBorder": "#686E76"}, "flowchart": {"subGraphTitleMargin": {"top": 16, "bottom": 16}}}}%%
flowchart LR
    subgraph ENV["<span style='font-size:18px;font-weight:500;white-space:nowrap;padding:0 16px'>Environment</span>"]
        direction LR
        A@{ icon: "mdi:bell", label: "Notifier" }
        B@{ icon: "mdi:email", label: "Email" }
        C@{ icon: "mdi:account-group", label: "Team" }
    end
    A --> B --> C
```

### Architecture with icons

Prefer `mdi` icons. They have no background box, but they render black unless the `themeCSS` in this init block sets them to the OutSystems dark grey.

```mermaid
%%{init: {"architecture": {"iconSize": 48}, "theme": "base", "themeVariables": {"primaryColor": "#FFFFFF","primaryTextColor": "#0A141E","primaryBorderColor": "#686E76","lineColor": "#686E76"}, "themeCSS": ".architecture-services svg, .architecture-groups svg { color: #686E76; fill: #686E76; }"}}%%
architecture-beta
    group cloud(mdi:cloud-outline)[OutSystems cloud]

    service gw(mdi:shield-lock)[Gateway] in cloud
    service app(mdi:server)[App server] in cloud
    service db(mdi:database)[Database] in cloud

    gw:R --> L:app
    app:R --> L:db
```

The built-in icons (`cloud`, `database`, `disk`, `internet`, `server`) render as white line icons on Mermaid's default blue squares, which are off-brand. Use them only with this `themeCSS` added to the init block, together with `"iconSize": 48` as in the recipe above. It recolors the services and the group icon:

```text
"themeCSS": ".architecture-services svg rect, .architecture-groups svg rect { fill: #F5F6FA !important; stroke: #686E76 !important; } .architecture-services svg line, .architecture-services svg circle, .architecture-services svg path, .architecture-services svg ellipse, .architecture-services svg polyline, .architecture-groups svg path { stroke: #686E76 !important; }"
```

Never put single quotes inside `themeCSS`. The parser drops the whole init block and the diagram reverts to Mermaid's defaults.

---

## Diagram-type recipes

### Flowchart (process / hierarchy)

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#FFFFFF","primaryTextColor": "#0A141E","primaryBorderColor": "#686E76","lineColor": "#686E76","secondaryColor": "#FFFFFF","clusterBkg": "#F5F6FA","clusterBorder": "#686E76"}, "flowchart": {"subGraphTitleMargin": {"top": 16, "bottom": 16}}}}%%
flowchart TD
    classDef start    fill:#FFFFFF,stroke:#686E76,color:#0A141E
    classDef stop     fill:#FFFFFF,stroke:#686E76,color:#0A141E
    classDef process  fill:#FFFFFF,stroke:#686E76,color:#0A141E
    classDef decision fill:#FFFFFF,stroke:#686E76,color:#0A141E

    S([Start]):::start --> A(Step One):::process
    A --> B{Is condition met?}:::decision
    B -->|"<span style='font-size:14px'>Yes</span>"| C(Path A):::process
    B -->|"<span style='font-size:14px'>No</span>"| D(Path B):::process
    C --> E([End]):::stop
    D --> E
```

### Sequence diagram (multi-actor interaction)

When using `autonumber`, add `"labelBoxBkgColor": "#686E76"` and `"labelTextColor": "#FFFFFF"` to themeVariables so the numbered circles render in OutSystems dark-grey with white text. Always include `noteBkgColor`, `noteBorderColor`, and `noteTextColor` so `Note over` boxes use the OutSystems palette instead of Mermaid's default yellow.

Some Mermaid renderers (notably VS Code's built-in Markdown preview) ignore these theme variables. Include a `themeCSS` block that targets the underlying CSS classes as a defensive override — it wins where theme variables don't.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#FFFFFF","primaryTextColor": "#0A141E","primaryBorderColor": "#686E76","lineColor": "#686E76","messageFontSize": "14px","labelBoxBkgColor": "#686E76","labelTextColor": "#FFFFFF","noteBkgColor": "#F5F6FA","noteBorderColor": "#686E76","noteTextColor": "#0A141E"}, "themeCSS": "circle.sequenceNumber, rect.labelBox { fill: #686E76 !important; stroke: #686E76 !important; } text.sequenceNumber, text.labelText { fill: #FFFFFF !important; } g.note rect, rect.note { fill: #F5F6FA !important; stroke: #686E76 !important; } g.note text { fill: #0A141E !important; }"}}%%
sequenceDiagram
    autonumber
    participant U as User
    participant S as Service
    participant D as Database

    U->>S: Request action
    S->>D: Query data
    D-->>S: Return data
    S-->>U: Response
```

### Architecture / infrastructure

Use `:::process` (grey border, rounded) for all component nodes. Use dashed arrows (`-.->`) and descriptive labels to indicate unavailable components — do not use `:::error` for component state.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#FFFFFF","primaryTextColor": "#0A141E","primaryBorderColor": "#686E76","lineColor": "#686E76","secondaryColor": "#F5F6FA","clusterBkg": "#F5F6FA","clusterBorder": "#686E76"}, "flowchart": {"subGraphTitleMargin": {"top": 16, "bottom": 16}}}}%%
flowchart TB
    classDef process   fill:#FFFFFF,stroke:#686E76,color:#0A141E
    classDef external  fill:#FFFFFF,stroke:#686E76,color:#0A141E
    classDef container fill:#F5F6FA,stroke:#686E76,color:#0A141E

    EXT(External Client):::external

    subgraph CLOUD["<span style='font-size:18px;font-weight:500;white-space:nowrap;padding:0 16px'>OutSystems Cloud Perimeter</span>"]
        direction TB
        GW(Gateway / WAF):::process
        subgraph CLUSTER["<span style='font-size:18px;font-weight:500;white-space:nowrap;padding:0 16px'>Kubernetes Cluster</span>"]
            direction TB
            APP1(App 1):::process
            APP2(App 2):::process
        end
    end

    EXT --> GW
    GW --> APP1
    GW --> APP2
```

### Entity - relationship (data model)

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#FFFFFF","primaryTextColor": "#0A141E","primaryBorderColor": "#686E76","lineColor": "#686E76"}}}%%
erDiagram
    ENTITY_A {
        int id PK
        string name
    }
    ENTITY_B {
        int id PK
        int entity_a_id FK
    }
    ENTITY_A ||--o{ ENTITY_B : "has many"
```

### Mindmap (concept hierarchy / remember)

Use HTML spans to set font size by depth. Set distinct branch colors explicitly via `cScale` variables — do **not** rely on Mermaid auto-coloring when `primaryColor` is overridden.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#FFFFFF","primaryTextColor": "#0A141E","primaryBorderColor": "#686E76","cScale0": "#D6E9FF","cScale1": "#FED06B","cScale2": "#38BDFF","cScale3": "#F85E40","cScale4": "#FEE2C8"}}}%%
mindmap
  root(("<b style='font-size:20px'>Core Concept</b>"))
    ["<span style='font-size:18px'>Topic A</span>"]
      ["<span style='font-size:16px'>Subtopic A1</span>"]
        ["<span style='font-size:14px'>Detail</span>"]
      ["<span style='font-size:16px'>Subtopic A2</span>"]
    ["<span style='font-size:18px'>Topic B</span>"]
      ["<span style='font-size:16px'>Subtopic B1</span>"]
    ["<span style='font-size:18px'>Topic C</span>"]
```

The five `cScale` values map to branches 0–4 in order of appearance. Add `cScale5`–`cScale9` if the mindmap has more than five top-level branches, using the same pastel palette logic.
