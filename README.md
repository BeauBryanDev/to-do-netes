<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Note Input</title>
</head>
<body>
    <h1>Input Note</h1>
<form action="/submitNote" method="POST">
    <label for="note">Enter your note:</label><br>
    <textarea id="note" name="note" rows="4" cols="50"></textarea><br>
    <input type="submit" value="Submit">
</form>
</body>
</html>