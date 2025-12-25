import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/note_model.dart';

class ApiService {
  // Ganti IP dengan IP Laptop Anda jika menggunakan HP fisik
  // Jika menggunakan Emulator Android, gunakan 10.0.2.2
  static const String baseUrl = 'http://10.0.2.2:8000';

  Future<List<Note>> fetchNotes() async {
    final response = await http.get(Uri.parse('$baseUrl/notes'));

    if (response.statusCode == 200) {
      List jsonResponse = json.decode(response.body);
      return jsonResponse.map((data) => Note.fromMap(data)).toList();
    } else {
      throw Exception('Gagal memuat data dari server');
    }
  }

  Future<void> addNote(Note note) async {
    final response = await http.post(
      Uri.parse('$baseUrl/notes'),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode(note.toMap()),
    );

    if (response.statusCode != 200) {
      throw Exception('Gagal menyimpan data');
    }
  }
}
