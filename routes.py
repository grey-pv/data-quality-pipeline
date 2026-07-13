from flask import Blueprint, request, jsonify
from quality import calcular_qualidade
from models import Run, QualityMetric
from extensions import db
import pandas as pd
import io


bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    return jsonify({
        "project": "Data Quality Pipeline",
        "endpoints": {
            "POST /upload": "Upload a CSV file for quality analysis",
            "GET /runs": "List all analysis runs",
            "GET /runs/<id>": "Get details of a specific run"
        }})




@bp.route('/upload', methods=['POST'])
def upload():
    
    #if its not a file return error
    try:
        file = request.files['file']
    except Exception as e:
        return jsonify({"error": "File not provided, please try again"}), 400

    #if its not a dataframe return error
    try:
        memory_file = io.StringIO(file.stream.read().decode("utf-8"))
        df = pd.read_csv(memory_file)
    except Exception as e:
        return jsonify({"error": "Invalid file format, please upload a CSV file"}), 400
    
    resultado = calcular_qualidade(df)
    
    run = Run(filename=file.filename,
              score=float(resultado["score"]),
              row_count=len(df))
    
    #if the database doesnt work return error
    try:
        db.session.add(run)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Database error, please try again"}), 500
    
    metric = QualityMetric(runs_id=run.id,
                           issues=resultado["issues"],
                           null_pct=float(resultado["pct_empty"]),
                           duplicate_pct=float(resultado["pct_dup"]))
    
    #if the database doesnt work return error
    try:
        db.session.add(metric)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Database error, please try againa"}), 500
    
    return jsonify({
        "id": run.id,
        "score": run.score,
        "issues": metric.issues
    })
    
    
@bp.route('/runs', methods=['GET'])
def list_all():
    
    runs = Run.query.order_by(Run.created_at.desc()).all()
    results = []
    
    for run in runs:
        results.append({"id":run.id,
                       "filename": run.filename,
                       "row_count": run.row_count,
                       "score": run.score,
                       "created_at": run.created_at.isoformat()
                       })
    
    return jsonify(results)

@bp.route('/runs/<id>', methods=['GET'])
def get_detail(id):
    
    run = Run.query.get_or_404(id)
    
    #if something goes wrong with the database return error
    try:
        metrics = QualityMetric.query.filter_by(runs_id=run.id).first()
        
        results = {"id":run.id,
                "filename": run.filename,
                "row_count": run.row_count,
                "score": run.score,
                "created_at": run.created_at.isoformat(),
                "null_pct": metrics.null_pct if metrics else 0,
                "duplicate_pct": metrics.duplicate_pct if metrics else 0,
                "issues": metrics.issues if metrics else []
                }
        return jsonify(results)
    except Exception as e:
        return jsonify({"error": "Error retrieving run details"}), 500
        