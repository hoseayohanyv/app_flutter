class Note {
  final int? id;
  final String title;
  final String content;

  Note({this.id, required this.title, required this.content});

  // Mengubah Map dari database menjadi Objek Note
  factory Note.fromMap(Map<String, dynamic> map) {
    return Note(id: map['id'], title: map['title'], content: map['content']);
  }

  // Mengubah Objek Note menjadi Map untuk disimpan ke database
  Map<String, dynamic> toMap() {
    return {if (id != null) 'id': id, 'title': title, 'content': content};
  }
}
