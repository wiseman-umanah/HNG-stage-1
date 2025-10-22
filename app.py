from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_limiter import Limiter
from datetime import datetime, timezone
from flask_limiter.util import get_remote_address
from error import SystemNotFound
from utils import *

app = Flask(__name__)

CORS(app)


# rate limiting
limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["200 per day", "50 per hour"],
    storage_uri="memory://",
)

LOCAL_MAPPING = {} # In-memory storage for strings


@app.route('/')
def index():
	return 'Hello, World!'


@app.route('/strings', methods=['POST'])
def add_string():
	try:
		string = request.get_json().get('value')
		if not string:
			data = {
				"status": "error",
				"message": "Invalid request body or missing 'value' field"
			}
			return jsonify(data), 400

		if not isinstance(string, str):
			data = {
				"status": "error",
				"message": "Invalid data type for 'value (must be string)"
			}
			return jsonify(data), 422

		string = string.strip()
		
		# generate hash
		hash_value: str = generate_hash(string)

		# confirm string existence
		if hash_value in LOCAL_MAPPING:
			data = {
				"status": "error",
				"message": "String already exists in the system"
			}
			return jsonify(data), 409

		frequency, uniqueness = character_freq_map(string)

		properties = {
			"length": char_count(string),
			"is_palindrome": is_palindrome(string),
			"unique_characters": uniqueness,
			"word_count": word_count(string),
			"sha256_hash": hash_value,
			"character_frequency_map": frequency
		}

		created_at = datetime.now(timezone.utc).isoformat()

		LOCAL_MAPPING[hash_value] = {
			"id": hash_value,
			"value": string,
			"properties": properties,
			"created_at": created_at
		}
		
		return jsonify(LOCAL_MAPPING[hash_value]), 201

	except Exception as e:
		data = {
			"status": "error",
			"message": str(e)
		}
		return jsonify(data), 500


@app.route('/strings', methods=['GET'])
def get_all_strings():
	filters = {}
	try:
		is_palindrome = request.args.get(
			"is_palindrome", 
			type=lambda x: x.lower() == "true" if x else None
		)
		min_length = request.args.get("min_length", type=int)
		max_length = request.args.get("max_length", type=int)
		contains_character = request.args.get("contains_character")

		results = []

		for record in LOCAL_MAPPING.values():
			props = record["properties"]
			value = record["value"]

			# Apply filters one by one
			if is_palindrome is not None and is_palindrome != props["is_palindrome"]:
				continue
			if is_palindrome is not None: filters["is_palindrome"] = is_palindrome

			if min_length is not None and props["length"] < min_length:
				continue
			if min_length is not None: filters["min_length"] = min_length

			if max_length is not None and props["length"] > max_length:
				continue
			if max_length is not None: filters["max_length"] = max_length

			if contains_character and contains_character not in value:
				continue
			if contains_character: filters["contains_character"] = contains_character

			results.append(record)

		return jsonify({
			"data": results,
			"count": len(results),
			"filter_applied": filters
		})

	except (TypeError, ValueError):
		data = {
			"status": "error",
			"message": "Invalid query parameter values or types"
		}
		return jsonify(data), 400

	except Exception as e:
		data = {
			"status": "error",
			"message": str(e)
		}
		return jsonify(data), 500


@app.route('/strings/filter-by-natural-language', methods=['GET'])
def get_all_strings_natural():
	try:
		query = request.args.get("query")

		if not query:
			data = {
				"status": "error",
				"message": "Unable to parse natural language query"
			}
			return jsonify(data), 400
		query = query.strip()

		hashed = generate_hash(query)
		
		if hashed not in HASHED_MAPPING:
			data = {
				"status": "error",
				"message": "Query parsed but resulted in conflicting filters"
			}
			return jsonify(data), 422

		filters = HASHED_MAPPING[hashed]

		results = []

		for record in LOCAL_MAPPING.values():
			props = record["properties"]
			value = record["value"]

			# Apply filters one by one
			if filters.get('is_palindrome', None) is not None and filters.get('is_palindrome', '') != props["is_palindrome"]:
				continue

			if filters.get('min_length', None) is not None and props["length"] < filters.get('min_length', 0):
				continue

			if filters.get("max_length", None) is not None and props["length"] > filters.get("max_length", 0):
				continue

			if filters.get("contains_character", None) is not None and filters.get("contains_character", None) not in value:
				continue

			results.append(record)

		return jsonify({
			"data": results,
			"count": len(results),
			"interpreted_query": {
				"original": query,
				"parsed_filters": filters
			}
		})

	except Exception as e:
		data = {
			"status": "error",
			"message": str(e)
		}
		return jsonify(data), 500


@app.route('/strings/<string_value>', methods=['GET', 'DELETE'])
def get_string(string_value: str):
	try:
		hashed = generate_hash(string_value)

		if hashed not in LOCAL_MAPPING:
			raise SystemNotFound()
		if request.method == "DELETE":
			del LOCAL_MAPPING[hashed]
			return jsonify(), 204

		data = LOCAL_MAPPING[hashed]
		return jsonify(data), 200
		
	except SystemNotFound as e:
		data = {
			"status": "error",
			"message": e.message
		}
		return jsonify(data), 404
	
	except Exception as e:
		data = {
			"status": "error",
			"message": str(e)
		}
		return jsonify(data), 500
	

if __name__ == '__main__':
	app.run(debug=True)
	