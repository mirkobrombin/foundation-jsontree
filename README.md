# jsontree

JSON for Foundation programs that look values up: a document is read once and then asked for values by
path, by key and by place, as often as needed.

- `Parse` reads a document. An error tells the line and the column.
- `String`, `Integer`, `Float` and `Bool` return the value at a path such as `servers.0.port`.
- `Find` and `Pointer` find a value, the second one by a JSON pointer such as `/servers/0/port`. `Root`,
  `Field`, `Item`, `Each` and `EachField` walk through them, and `Kind`, `Len`, `AsString`, `AsInteger`,
  `AsFloat` and `AsBool` tell what they are. `Number` names a value of the document for later.
- `Raw` returns a value as it is written, which keeps numbers of any size whole.
- `Same` compares values by what they mean. The order of keys does not count, and `1.0` is `1`.
- `Text` and `Pretty` write a document. `NewWriter` and `NewPrettyWriter` write one value by value.

Values nest 512 deep at most. Of equal keys in a map, the last one counts. To read values straight into
structs, use `std.json`, and `gojson` to write the same bytes as Go.

## Use

```
dependency jsontree ^0.1.0 registry foundation
```

```foundation
import jsontree

fn portOf(source String) Result<i64, String> {
    const config = jsontree.Parse(source) else reason {
        return .Err(reason)
    }
    const port = config.Integer("server.port") else {
        return .Err("the server has no port")
    }
    .Ok(port)
}

fn greeting(name String) Result<String, String> {
    var out = jsontree.NewWriter()
    out.StartMap()
    out.Key("hello")
    out.String(name)
    out.End()
    out.Finish()
}
```

The tests read all files of the [JSONTestSuite](https://github.com/nst/JSONTestSuite), compare what they
hold with Python, and read again what they write. `gen/main.py` packs them.

## License

MIT OR Apache-2.0.
